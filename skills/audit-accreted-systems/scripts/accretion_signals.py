"""Read-only git-history signals for an accretion audit.

Reports, per month or quarter: churn, deletion share, files created and removed, how many files
and modules an ordinary commit touches, and how much code arrived in bulk commits; then the
module pairs that change together most. These are history signals for the audit to explain, not
verdicts. It runs only `git rev-parse` and `git log` and needs nothing outside the standard library.

    python accretion_signals.py --repo PATH [--path SUBDIR] [--since 2026-01-01] [--until DATE]
        [--window month|quarter] [--depth 2] [--sweep-files 50] [--top 10]
        [--include-generated] [--json]
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import subprocess
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import date
from itertools import combinations

RS, US = "\x1e", "\x1f"
BRACE = re.compile(r"\{([^{}]*) => ([^{}]*)\}")
GENERATED_DIRS = {"node_modules", "vendor", "third_party", "dist", "build", "target", ".venv", "venv",
                  "__pycache__", ".next", "coverage"}
GENERATED_FILES = {"package-lock.json", "yarn.lock", "pnpm-lock.yaml", "poetry.lock", "uv.lock", "Pipfile.lock",
                   "Cargo.lock", "Gemfile.lock", "composer.lock", "go.sum"}
GENERATED_SUFFIXES = (".min.js", ".min.css", ".map", ".snap")
MAX_PAIR_MODULES = 8  # commits touching more modules than this add no pairs: they say little about coupling


@dataclass
class Commit:
    sha: str
    date: date
    files: dict[str, tuple[int, int]] = field(default_factory=dict)
    created: set[str] = field(default_factory=set)
    deleted: set[str] = field(default_factory=set)
    binary: int = 0


def normalize_path(raw: str) -> str:
    """Resolve git's rename notation (`a/{b => c}/d`, `old => new`) to the new path."""
    path = BRACE.sub(lambda m: m.group(2), raw.strip())
    if " => " in path:
        path = path.split(" => ", 1)[1]
    return re.sub(r"/{2,}", "/", path).strip("/")


def module_of(path: str, depth: int) -> str:
    parts = path.split("/")[:-1]
    return "/".join(parts[:depth]) or "."


def is_generated(path: str) -> bool:
    parts = path.split("/")
    name = parts[-1]
    return (bool(GENERATED_DIRS.intersection(parts[:-1])) or name in GENERATED_FILES
            or name.endswith(GENERATED_SUFFIXES))


def parse_log(text: str, include_generated: bool = False) -> tuple[list[Commit], int]:
    """Parse `git log --numstat --summary` output; return commits and the count of generated entries dropped."""
    commits: list[Commit] = []
    excluded = 0
    for block in text.split(RS)[1:]:
        lines = block.splitlines()
        sha, day = lines[0].split(US)
        current = Commit(sha=sha, date=date.fromisoformat(day))
        for line in lines[1:]:
            if "\t" in line:
                added, deleted, raw = line.split("\t", 2)
                path = normalize_path(raw)
                if not include_generated and is_generated(path):
                    excluded += 1
                    continue
                if added == "-":
                    current.binary += 1
                    current.files[path] = (0, 0)
                else:
                    current.files[path] = (int(added), int(deleted))
            elif line.startswith((" create mode ", " delete mode ")):
                path = normalize_path(line.split(" ", 4)[4])
                if include_generated or not is_generated(path):
                    (current.created if line.startswith(" create") else current.deleted).add(path)
        commits.append(current)
    return commits, excluded


def window_of(day: date, window: str) -> str:
    return f"{day.year}-Q{(day.month - 1) // 3 + 1}" if window == "quarter" else f"{day.year}-{day.month:02d}"


def percentile(values: list[int], q: float) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    return ordered[min(len(ordered) - 1, int(q * len(ordered)))]


def summarize(commits: list[Commit], depth: int, sweep_files: int, top: int, window: str = "month") -> dict:
    groups: dict[str, list[Commit]] = defaultdict(list)
    for c in sorted(commits, key=lambda c: c.date):
        groups[window_of(c.date, window)].append(c)
    windows = []
    for name, group in groups.items():
        sweeps = [c for c in group if len(c.files) > sweep_files]
        ordinary = [c for c in group if c.files and len(c.files) <= sweep_files]
        added = sum(a for c in group for a, _ in c.files.values())
        deleted = sum(d for c in group for _, d in c.files.values())
        bulk = sum(a for c in sweeps for a, _ in c.files.values())
        spans = [len(c.files) for c in ordinary]
        modules = [len({module_of(p, depth) for p in c.files}) for c in ordinary]
        windows.append({
            "window": name, "commits": len(group), "sweeps": len(sweeps),
            "added": added, "deleted": deleted,
            "deletion_share": deleted / (added + deleted) if added + deleted else None,
            "files_created": sum(len(c.created) for c in group),
            "files_deleted": sum(len(c.deleted) for c in group),
            "median_files": statistics.median(spans) if spans else None,
            "p90_files": percentile(spans, 0.9),
            "multi_module_share": sum(m > 1 for m in modules) / len(modules) if modules else None,
            "bulk_added_share": bulk / added if added else None,
        })
    touches: Counter[str] = Counter()
    shared: Counter[tuple[str, str]] = Counter()
    for c in commits:
        if not c.files or len(c.files) > sweep_files:
            continue
        mods = sorted({module_of(p, depth) for p in c.files})
        touches.update(mods)
        if len(mods) <= MAX_PAIR_MODULES:
            shared.update(combinations(mods, 2))
    pairs = [{"a": a, "b": b, "shared": n, "coupling": round(n / ((touches[a] + touches[b]) / 2), 2)}
             for (a, b), n in shared.items() if n >= 2]
    pairs.sort(key=lambda p: (-p["shared"], -p["coupling"], p["a"], p["b"]))
    return {"commits": len(commits), "sweeps": sum(w["sweeps"] for w in windows),
            "windows": windows, "cochange": pairs[:top]}


def git(repo: str, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", repo, "-c", "core.quotepath=off", *args],
                          capture_output=True, text=True, encoding="utf-8", errors="replace")


def fmt(value, pct: bool = False) -> str:
    if value is None:
        return "–"
    if pct:
        return f"{value:.0%}"
    return f"{value:g}" if isinstance(value, float) else str(value)


def render(result: dict, header: str, notes: list[str]) -> str:
    out = [f"# Accretion signals: {header}", ""]
    out += [f"- {n}" for n in notes]
    if not result["commits"]:
        return "\n".join(out + ["", "No commits in range."]) + "\n"
    out += ["", "| Window | Commits | Bulk commits | Added | Deleted | Deletion share | Files created | Files removed "
            "| Files per commit (median / p90) | Commits spanning modules | Added in bulk |",
            "|---|---|---|---|---|---|---|---|---|---|---|"]
    for w in result["windows"]:
        out.append(f"| {w['window']} | {w['commits']} | {w['sweeps']} | {w['added']} | {w['deleted']} "
                   f"| {fmt(w['deletion_share'], True)} | {w['files_created']} | {w['files_deleted']} "
                   f"| {fmt(w['median_files'])} / {fmt(w['p90_files'])} | {fmt(w['multi_module_share'], True)} "
                   f"| {fmt(w['bulk_added_share'], True)} |")
    out += ["", "## Modules that change together", ""]
    if result["cochange"]:
        out += ["| Module | Module | Shared commits | Coupling |", "|---|---|---|---|"]
        out += [f"| {p['a']} | {p['b']} | {p['shared']} | {p['coupling']:.2f} |" for p in result["cochange"]]
    else:
        out.append("No module pair changed together in two or more ordinary commits.")
    return "\n".join(out) + "\n"


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--repo", default=".")
    ap.add_argument("--path", help="limit to commits touching this path")
    ap.add_argument("--since")
    ap.add_argument("--until")
    ap.add_argument("--window", choices=("month", "quarter"), default="month")
    ap.add_argument("--depth", type=int, default=2, help="path segments that name a module (default 2)")
    ap.add_argument("--sweep-files", type=int, default=50, help="a commit touching more files is a bulk commit")
    ap.add_argument("--top", type=int, default=10)
    ap.add_argument("--include-generated", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    try:
        top_level = git(args.repo, "rev-parse", "--show-toplevel")
    except FileNotFoundError:
        print("accretion_signals: git is not installed or not on PATH", file=sys.stderr)
        return 2
    if top_level.returncode != 0:
        print(f"accretion_signals: not a git repository: {args.repo}", file=sys.stderr)
        return 2
    notes = []
    if git(args.repo, "rev-parse", "--is-shallow-repository").stdout.strip() == "true":
        notes.append("Shallow clone: history is truncated, so early windows are missing.")
    commits, excluded = [], 0
    if git(args.repo, "rev-parse", "--verify", "-q", "HEAD").returncode == 0:
        cmd = ["log", "--no-merges", "-M", "--numstat", "--summary", "--date=short", "--format=%x1e%H%x1f%ad"]
        if args.since:
            cmd.append(f"--since={args.since}")
        if args.until:
            cmd.append(f"--until={args.until}")
        log = git(args.repo, *cmd, "--", *([args.path] if args.path else []))
        if log.returncode != 0:
            print(f"accretion_signals: git log failed: {log.stderr.strip().splitlines()[-1]}", file=sys.stderr)
            return 2
        commits, excluded = parse_log(log.stdout, args.include_generated)
    result = summarize(commits, args.depth, args.sweep_files, args.top, args.window)
    result["excluded_generated_entries"] = excluded
    if args.json:
        print(json.dumps(result, indent=2, default=str))
        return 0
    notes += [f"Commits: {result['commits']}; bulk commits (over {args.sweep_files} files): {result['sweeps']}; "
              f"generated or vendored file entries left out: {excluded}.",
              "Merges are left out. Signals describe history; the audit explains them."]
    print(render(result, top_level.stdout.strip() + (f" ({args.path})" if args.path else ""), notes), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
