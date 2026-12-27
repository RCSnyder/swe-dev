"""Tests for accretion_signals.py, the read-only git-history probe used by audit-accreted-systems."""
from __future__ import annotations

import io
import json
import os
import shutil
import subprocess
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))

import accretion_signals as sig  # noqa: E402

RS, US = "\x1e", "\x1f"

# Two ordinary commits, one with a binary file, a lockfile and a brace rename.
LOG = (
    f"{RS}aaa{US}2026-01-05\n"
    "\n"
    "10\t2\tsrc/api/handler.py\n"
    "4\t0\tsrc/db/models.py\n"
    "-\t-\tdocs/diagram.png\n"
    "300\t120\tpackage-lock.json\n"
    " create mode 100644 src/db/models.py\n"
    f"{RS}bbb{US}2026-02-10\n"
    "\n"
    "3\t3\tsrc/{api => web}/handler.py\n"
    "0\t25\tsrc/legacy/old.py\n"
    " delete mode 100644 src/legacy/old.py\n"
    " rename src/{api => web}/handler.py (80%)\n"
)


def commit(sha: str, day: date, *paths: str, added: int = 1, deleted: int = 0) -> sig.Commit:
    return sig.Commit(sha=sha, date=day, files={p: (added, deleted) for p in paths})


class NormalizePathTest(unittest.TestCase):
    def test_renames_resolve_to_the_new_path(self):
        cases = {
            "src/{old => new}/a.py": "src/new/a.py",
            "{a => b}/c.py": "b/c.py",
            "a.py => b.py": "b.py",
            "src/{ => sub}/x.py": "src/sub/x.py",
            "src/{sub => }/x.py": "src/x.py",
            "plain/path.py": "plain/path.py",
        }
        for raw, expected in cases.items():
            with self.subTest(raw=raw):
                self.assertEqual(sig.normalize_path(raw), expected)

    def test_module_is_the_directory_cut_to_depth(self):
        self.assertEqual(sig.module_of("README.md", 2), ".")
        self.assertEqual(sig.module_of("a/d.py", 2), "a")
        self.assertEqual(sig.module_of("a/b/c/d.py", 2), "a/b")
        self.assertEqual(sig.module_of("a/b/c/d.py", 1), "a")


class ParseLogTest(unittest.TestCase):
    def test_reads_numstat_creations_deletions_and_binaries(self):
        commits, excluded = sig.parse_log(LOG)
        self.assertEqual([c.sha for c in commits], ["aaa", "bbb"])
        first, second = commits
        self.assertEqual(first.date, date(2026, 1, 5))
        self.assertEqual(first.files["src/api/handler.py"], (10, 2))
        self.assertEqual(first.files["docs/diagram.png"], (0, 0))
        self.assertEqual(first.binary, 1)
        self.assertEqual(first.created, {"src/db/models.py"})
        self.assertIn("src/web/handler.py", second.files)
        self.assertEqual(second.deleted, {"src/legacy/old.py"})
        self.assertEqual(excluded, 1)

    def test_generated_paths_are_dropped_by_default_and_kept_on_request(self):
        commits, _ = sig.parse_log(LOG)
        self.assertNotIn("package-lock.json", commits[0].files)
        commits, excluded = sig.parse_log(LOG, include_generated=True)
        self.assertIn("package-lock.json", commits[0].files)
        self.assertEqual(excluded, 0)

    def test_vendored_directories_count_as_generated(self):
        for path in ("node_modules/x/i.js", "web/dist/app.js", "vendor/lib.go", "a/b.min.js"):
            with self.subTest(path=path):
                self.assertTrue(sig.is_generated(path))
        self.assertFalse(sig.is_generated("src/distance.py"))


class SummarizeTest(unittest.TestCase):
    def test_no_commits_gives_an_explicit_empty_result(self):
        result = sig.summarize([], depth=2, sweep_files=50, top=5)
        self.assertEqual(result["commits"], 0)
        self.assertEqual(result["windows"], [])
        self.assertEqual(result["cochange"], [])

    def test_window_reports_churn_deletion_share_and_span(self):
        commits = [
            commit("1", date(2026, 3, 1), "a/x.py", added=30, deleted=10),
            commit("2", date(2026, 3, 2), "a/x.py", "b/y.py", "c/z.py", added=10, deleted=0),
            commit("3", date(2026, 4, 1), "a/x.py", added=5, deleted=5),
        ]
        result = sig.summarize(commits, depth=1, sweep_files=50, top=5)
        march, april = result["windows"]
        self.assertEqual(march["window"], "2026-03")
        self.assertEqual(march["commits"], 2)
        self.assertEqual(march["added"], 60)
        self.assertEqual(march["deleted"], 10)
        self.assertAlmostEqual(march["deletion_share"], 10 / 70)
        self.assertEqual(march["median_files"], 2)
        self.assertEqual(march["multi_module_share"], 0.5)
        self.assertEqual(april["window"], "2026-04")

    def test_quarter_windows(self):
        commits = [commit("1", date(2026, 1, 9), "a.py"), commit("2", date(2026, 3, 30), "a.py")]
        result = sig.summarize(commits, depth=1, sweep_files=50, top=5, window="quarter")
        self.assertEqual([w["window"] for w in result["windows"]], ["2026-Q1"])

    def test_sweep_commits_are_counted_but_kept_out_of_span(self):
        big = commit("big", date(2026, 5, 1), *[f"m{i}/f.py" for i in range(60)], added=10)
        small = commit("small", date(2026, 5, 2), "a/x.py", added=10)
        result = sig.summarize([big, small], depth=1, sweep_files=50, top=5)
        (may,) = result["windows"]
        self.assertEqual(result["sweeps"], 1)
        self.assertEqual(may["sweeps"], 1)
        self.assertEqual(may["median_files"], 1)
        self.assertEqual(may["added"], 610)
        self.assertAlmostEqual(may["bulk_added_share"], 600 / 610)

    def test_cochange_pairs_report_shared_commits_and_coupling_degree(self):
        commits = [
            commit("1", date(2026, 6, 1), "a/1.py", "b/1.py"),
            commit("2", date(2026, 6, 2), "a/2.py", "b/2.py"),
            commit("3", date(2026, 6, 3), "a/3.py"),
            commit("4", date(2026, 6, 4), "c/1.py"),
        ]
        result = sig.summarize(commits, depth=1, sweep_files=50, top=5)
        self.assertEqual(result["cochange"], [{"a": "a", "b": "b", "shared": 2, "coupling": 0.8}])


@unittest.skipUnless(shutil.which("git"), "git is not installed")
class MainTest(unittest.TestCase):
    def run_main(self, *argv: str) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = sig.main(list(argv))
        return code, out.getvalue(), err.getvalue()

    def test_outside_a_repository_exits_2_with_one_line(self):
        with TemporaryDirectory() as tmp, patch.dict(os.environ, {"GIT_CEILING_DIRECTORIES": str(Path(tmp).parent)}):
            code, out, err = self.run_main("--repo", tmp)
        self.assertEqual(code, 2)
        self.assertEqual(out, "")
        self.assertEqual(len(err.strip().splitlines()), 1)
        self.assertIn("not a git repository", err)

    def test_reads_a_real_history(self):
        with TemporaryDirectory() as tmp:
            git = ["git", "-C", tmp, "-c", "user.name=t", "-c", "user.email=t@example.com"]
            subprocess.run(["git", "init", "-q", tmp], check=True)
            for name, files in (("one", ["a/x.py", "b/y.py"]), ("two", ["a/x.py", "b/y.py"]), ("three", ["a/x.py"])):
                for f in files:
                    path = Path(tmp, f)
                    path.parent.mkdir(parents=True, exist_ok=True)
                    with path.open("a", encoding="utf-8") as handle:
                        handle.write(f"{name}\n")
                subprocess.run([*git, "add", "-A"], check=True)
                subprocess.run([*git, "commit", "-q", "-m", name], check=True)
            code, out, _ = self.run_main("--repo", tmp, "--depth", "1", "--json")
        self.assertEqual(code, 0)
        result = json.loads(out)
        self.assertEqual(result["commits"], 3)
        self.assertEqual(result["cochange"][0]["shared"], 2)

    def test_markdown_report_says_when_there_are_no_commits(self):
        with TemporaryDirectory() as tmp:
            subprocess.run(["git", "init", "-q", tmp], check=True)
            code, out, _ = self.run_main("--repo", tmp)
        self.assertEqual(code, 0)
        self.assertIn("No commits in range", out)


if __name__ == "__main__":
    unittest.main()
