import math
import unittest

from scripts.query_batches import estimate_groups, plan


class QueryBatchTests(unittest.TestCase):
    def test_equal_slots_and_deterministic_dispatch(self):
        work = {f"q{i}": i % 9 + 1 for i in range(48)}
        groups = plan(work, 8)
        self.assertEqual(groups, plan(dict(reversed(list(work.items()))), 8))
        self.assertEqual([len(g) for g in groups], [6]*8)
        self.assertCountEqual(sum(groups, []), list(work))
        costs = [sum(work[key] for key in g) for g in groups]
        self.assertEqual(costs, sorted(costs, reverse=True))

    def test_spreads_slow_questions_with_equal_slots(self):
        work = {"a": 16, "b": 15, "c": 4, "d": 1}
        self.assertEqual(plan(work, 2), [["b", "c"], ["a", "d"]])

    def test_uneven_and_single_groups(self):
        for n in range(1, 24):
            work = {str(k): (1 if k else 100) for k in range(n)}
            for size in range(1, n+1):
                groups = plan(work, size)
                self.assertEqual(len(groups), size)
                self.assertCountEqual(sum(groups, []), list(work))
                counts = list(map(len, groups))
                self.assertLessEqual(max(counts) - min(counts), 1)

    def test_estimates_use_aggregate_metadata_only(self):
        values = estimate_groups({"p": 105, "q": 45}, {
            "p": {"a": (1, 100), "b": (2, 100), "c": (2, 500000)},
            "q": {"d": (0, 0)}})
        self.assertLess(values["a"], values["b"])
        self.assertLess(values["b"], values["c"])
        self.assertAlmostEqual(values["d"], 45)
        self.assertAlmostEqual(sum(values.values()), 150)

    def test_bad_or_incomplete_inputs(self):
        for costs, cap in [({}, 1), ({"a": 1}, 0), ({"b": 3}, 2), ({"a": math.inf}, 1),
                           ({"c": 0}, 1), ({"d": math.nan}, 1), ({"": 1}, 1)]:
            with self.assertRaises(ValueError):
                plan(costs, cap)
        for times, volumes in [
                ({"x": 3}, {"x": {}}), ({"x": 4}, {"z": {"a": (1, 1)}}),
                ({"x": 2}, {"x": {"a": (1, -4)}}), ({"x": -1}, {"x": {"a": (1, 2)}}),
                ({"x": 5, "y": 4}, {"x": {"a": (1, 2)}, "y": {"a": (1, 4)}})]:
            with self.assertRaises(ValueError):
                estimate_groups(times, volumes)
