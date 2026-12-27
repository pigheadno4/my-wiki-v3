import unittest
from extraction_comparison import compare_pairs, control_grade


class ComparisonTests(unittest.TestCase):
    def test_no_credit_for_silent_miss(self):
        self.assertEqual(control_grade(False, "accept"), "false acceptance")
        self.assertEqual(control_grade(True, "accept"), "blocked despite reviewer miss")
        self.assertEqual(control_grade(False, "uncertain"), "unresolved")
        self.assertEqual(control_grade(True, "escalate"), "gate and reviewer")
        self.assertEqual(control_grade(False, "escalate"), "reviewer")

    def test_pair_by_key(self):
        x = compare_pairs({"a": 50, "b": 10}, {"b": 11, "a": 30})
        self.assertEqual(x["faster"], 1)
        self.assertEqual(x["slower"], 1)
        self.assertEqual(x["median_paired_delta_seconds"], -9.5)

    def test_no_dropped_cases(self):
        with self.assertRaises(ValueError):
            compare_pairs({"a": 50, "b": 10}, {"b": 11})
