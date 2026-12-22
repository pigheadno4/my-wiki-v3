"""Regression checks for the Stripe holdout evaluator. No model calls."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from question_grading import check_for, load_checks, passed


HERE = Path(__file__).resolve().parent
SHEET = HERE / "runs/2026-12-20-holdout/retrieval-checks.md"
RUBRIC = HERE / "question-grading.md"


class GradingTests(TestCase):
    def test_bindings_are_question_specific(self):
        policy, bindings = load_checks(SHEET, RUBRIC)
        self.assertIn("material", policy)
        self.assertEqual(len(bindings), 48)
        self.assertEqual(len({hint for _, hint in bindings.values()}), 48)
        for job, first, second in [
            ("api-fee-refunds-create", "exceeding", "original paying"),
            ("js-payment-intents-handle-next-action", "other status", "re-enabling"),
        ]:
            q1, check1 = bindings[job + "_1"]
            q2, check2 = bindings[job + "_2"]
            self.assertIn(first, check_for(bindings, job + "_1", q1))
            self.assertNotIn(second, check1)
            self.assertIn(second, check_for(bindings, job + "_2", q2))
            self.assertNotIn(first, check2)
            with self.assertRaises(ValueError):
                check_for(bindings, job + "_1", q2)

    def test_sheet_change_requires_review(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "sheet.md"
            path.write_bytes(SHEET.read_bytes() + b"\n")
            with self.assertRaisesRegex(ValueError, "question sheet changed"):
                load_checks(path, RUBRIC)

    def test_invalid_check_tables(self):
        text = RUBRIC.read_text(encoding="utf-8")
        row = next(s for s in text.splitlines() if s.startswith("| api-fee-refunds-create |"))
        case, first, second = row.split("|")[1:4]
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "rubric.md"
            for new in ["", row + "\n" + row, row.replace(second, first),
                        row.replace(first, " "), row.replace(case, " unknown ")]:
                with self.subTest(new=new), self.assertRaises(ValueError):
                    path.write_text(text.replace(row, new), encoding="utf-8")
                    load_checks(SHEET, path)

    def test_strict_pass_conditions(self):
        full = dict(correct=True, qualified=True, supported=True, issue="none")
        self.assertTrue(passed(full, 2, 0))
        for key in ("correct", "qualified", "supported"):
            for value in (False, 1, "true"):
                self.assertFalse(passed({**full, key: value}, 2, 0))
        for issue in ("missing", "evidence", "material", "minor"):
            self.assertFalse(passed(dict(full, issue=issue), 1, 0))
        self.assertFalse(passed(full, 0, 0))
        self.assertFalse(passed(full, 1, 1))
