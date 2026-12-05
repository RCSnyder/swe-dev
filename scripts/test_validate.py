"""Tests for the generators and patterns in validate.py (run by validate.py itself)."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import validate  # noqa: E402


class SlugTest(unittest.TestCase):
    def test_matches_github_heading_anchors(self):
        cases = {
            "Running isolated": "running-isolated",
            "K1 — Verifier vs solver": "k1--verifier-vs-solver",
            "Phase 0: Edge cases": "phase-0-edge-cases",
            "`fork` and **bold**": "fork-and-bold",
            "snake_case stays": "snake_case-stays",
        }
        for title, anchor in cases.items():
            with self.subTest(title=title):
                self.assertEqual(validate.slug(title), anchor)


class TocTest(unittest.TestCase):
    def test_skips_single_title_and_numbers_duplicate_anchors(self):
        text = "# Title\n\n## Setup\n\n## Setup\n\n## Contents\n"
        self.assertEqual(
            validate.toc(text).splitlines()[2:],
            ["- [Setup](#setup)", "- [Setup](#setup-1)", "- [Contents](#contents-1)"],
        )

    def test_ignores_headings_inside_fences(self):
        text = "# Title\n\n```text\n# not a heading\n## nor this\n```\n\n## Real\n"
        self.assertEqual(validate.toc(text).splitlines()[2:], ["- [Real](#real)"])

    def test_nests_sections_when_a_file_has_several_h1s(self):
        text = "# Part A\n\n## One\n\n# Part B\n"
        self.assertEqual(
            validate.toc(text).splitlines()[2:],
            ["- [Part A](#part-a)", "  - [One](#one)", "- [Part B](#part-b)"],
        )

    def test_insertion_goes_after_the_title_and_is_idempotent(self):
        text = "# Title\n\nIntro.\n\n## Section\n\nBody.\n"
        expected = (f"# Title\n\n{validate.TOC_START}\n## Contents\n\n- [Section](#section)\n"
                    f"{validate.TOC_END}\n\nIntro.\n\n## Section\n\nBody.\n")
        self.assertEqual(validate.with_toc(text), expected)
        self.assertEqual(validate.with_toc(expected), expected)

    def test_stale_or_misplaced_blocks_are_replaced_by_one_canonical_block(self):
        stale = (f"# Title\n\nIntro.\n\n\n{validate.TOC_START}\n## Contents\n\n- [Gone](#gone)\n"
                 f"{validate.TOC_END}\n\n\n## Section\n")
        self.assertEqual(validate.with_toc(stale), validate.with_toc("# Title\n\nIntro.\n\n## Section\n"))

    def test_files_without_a_title_get_the_block_at_the_top(self):
        self.assertEqual(validate.with_toc("## Only\n"),
                         f"{validate.TOC_START}\n## Contents\n\n- [Only](#only)\n{validate.TOC_END}\n\n## Only\n")


class TableTest(unittest.TestCase):
    def test_rows_link_skills_and_mark_how_they_run(self):
        skills = [
            {"name": "doing-a", "summary": "Does a | b.", "forked": False, "explicit": False},
            {"name": "doing-b", "summary": "Does b.", "forked": True, "explicit": True},
        ]
        self.assertEqual(validate.skills_table(skills).splitlines()[2:], [
            "| [doing-a](skills/doing-a/SKILL.md) | Does a \\| b. | inline |",
            "| [doing-b](skills/doing-b/SKILL.md) | Does b. | isolated, explicit only |",
        ])


class PatternTest(unittest.TestCase):
    def test_hardcoded_count_catches_skill_and_agent_counts_only(self):
        for text in ("15 skills", "15 composable skills", "3 agents"):
            with self.subTest(text=text):
                self.assertTrue(validate.HARDCODED_COUNT.search(text))
        for text in ("under 500 lines", "composable skills", "a six-step loop", "at most 64 chars"):
            with self.subTest(text=text):
                self.assertFalse(validate.HARDCODED_COUNT.search(text))

    def test_named_skills_reads_boundaries_in_descriptions(self):
        desc = ("Not for quick edits (make-high-bar-changes), dossiers "
                "(write-theoretical-minimum-dossiers, invoked explicitly), exams (GCSE, A-level), "
                "or (design-time) tradeoffs.")
        self.assertEqual(validate.named_skills(desc, ["make", "write"]),
                         ["make-high-bar-changes", "write-theoretical-minimum-dossiers"])
        self.assertEqual(validate.named_skills(desc, []), [])


class VerbTest(unittest.TestCase):
    def test_reads_the_first_column_of_the_verb_table(self):
        table = ("| Verb | Means |\n|---|---|\n| `verify` | Decide whether a claim holds |\n"
                 "| `make` | Carry out a code change |\n\nProse with `code` | pipes stays out.\n")
        self.assertEqual(validate.approved_verbs(table), ["verify", "make"])

    def test_agents_md_has_a_verb_table(self):
        self.assertTrue(validate.approved_verbs(validate.AGENTS.read_text(encoding="utf-8")))

    def test_third_person_matches_how_descriptions_open(self):
        cases = {"verify": "verifies", "coach": "coaches", "audit": "audits", "optimize": "optimizes",
                 "assure": "assures", "survey": "surveys", "fix": "fixes"}
        for verb, opener in cases.items():
            with self.subTest(verb=verb):
                self.assertEqual(validate.third_person(verb), opener)


if __name__ == "__main__":
    unittest.main()
