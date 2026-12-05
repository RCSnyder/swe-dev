"""Checks the shape of this skill's evaluation cases.

The cases are specifications for paired with-skill and without-skill runs, not results; these
tests only keep the file well formed so a runner can trust it.
"""
from __future__ import annotations

import json
import unittest
from pathlib import Path

CASES = Path(__file__).resolve().parent.parent / "evals" / "cases.json"


class EvalCasesTest(unittest.TestCase):
    def setUp(self) -> None:
        self.cases = json.loads(CASES.read_text(encoding="utf-8"))

    def test_is_a_nonempty_list(self) -> None:
        self.assertIsInstance(self.cases, list)
        self.assertTrue(self.cases)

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

    def test_covers_positive_and_negative_activation(self) -> None:
        self.assertEqual({case["activation"] for case in self.cases}, {True, False})


if __name__ == "__main__":
    unittest.main()
