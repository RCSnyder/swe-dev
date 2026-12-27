"""Checks the shape of this skill's evaluation cases.

The cases specify paired with-skill and without-skill runs and routing runs; they are not results.
These tests only keep the file well formed so a runner can trust it.
"""
from __future__ import annotations

import json
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
CASES = SKILL / "evals" / "cases.json"


class EvalCasesTest(unittest.TestCase):
    def setUp(self) -> None:
        self.cases = json.loads(CASES.read_text(encoding="utf-8"))

    def test_ids_are_unique(self) -> None:
        ids = [case["id"] for case in self.cases]
        self.assertEqual(len(ids), len(set(ids)))

    def test_every_case_is_complete(self) -> None:
        for case in self.cases:
            with self.subTest(case=case.get("id")):
                self.assertIsInstance(case["activation"], bool)
                self.assertTrue(case["prompt"].strip())
                self.assertTrue(case["must"] and all(item.strip() for item in case["must"]))
                self.assertTrue(case["must_not"] and all(item.strip() for item in case["must_not"]))

    def test_both_directions_have_at_least_three_cases(self) -> None:
        for activation in (True, False):
            with self.subTest(activation=activation):
                self.assertGreaterEqual(sum(case["activation"] is activation for case in self.cases), 3)

    def test_routing_cases_name_a_real_skill_or_a_direct_answer(self) -> None:
        skills = {path.name for path in SKILL.parent.iterdir() if (path / "SKILL.md").is_file()}
        for case in self.cases:
            if case["activation"]:
                continue
            with self.subTest(case=case["id"]):
                self.assertIn(case["must"][0], skills | {"answer directly"})


if __name__ == "__main__":
    unittest.main()
