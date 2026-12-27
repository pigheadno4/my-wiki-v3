"""Braintree merge priority at the shared lease boundary."""

import tempfile
import unittest
from pathlib import Path

from scripts.braintree_merge_order import ReviewOrder, next_review, try_admit
from scripts.stripe_ingest_scheduler import CallPool


class MergeOrderTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.pool = CallPool(Path(directory.name), 10, 8)

    def test_encoded_size_then_first_contributor_then_path(self):
        a = ReviewOrder.from_prompt("a", [8, 2], "€")
        b = ReviewOrder.from_prompt("b", [2], "abc")
        c = ReviewOrder.from_prompt("c", [3], "abc")
        d = ReviewOrder.from_prompt("d", [1], "xy")
        self.assertEqual(a.byte_count, 3)
        self.assertEqual(next_review([d, c, b, a]), a)
        self.assertEqual(next_review([d, c, b]), b)
        self.assertEqual(next_review([d, c]), c)
        self.assertIsNone(next_review([]))

    def test_refill_reconsiders_newly_ready_work_at_reduced_limit(self):
        self.pool.reduce()
        leases = [self.pool.try_acquire() for _ in range(8)]
        for lease in leases:
            self.addCleanup(lease.close)
        ready = {"a": ReviewOrder.from_prompt("a", [1], "a")}
        self.assertIsNone(try_admit(ready, self.pool, lambda _: True))
        ready["b"] = ReviewOrder.from_prompt("b", [2], "bigger")
        leases[0].close()
        chosen, lease = try_admit(ready, self.pool, lambda _: True)
        with lease:
            self.assertEqual(chosen.target, "b")
            self.assertEqual(list(ready), ["a"])
            self.assertIsNone(self.pool.try_acquire())
        chosen, lease = try_admit(ready, self.pool, lambda _: True)
        with lease:
            self.assertEqual(chosen.target, "a")
        self.assertFalse(ready)

    def test_stale_order_returns_lease_without_losing_the_job(self):
        ready = {"a": ReviewOrder.from_prompt("a", [1], "old")}
        changed = ReviewOrder.from_prompt("a", [1], "new")
        with self.assertRaises(ValueError):
            try_admit(ready, self.pool, lambda order: order == changed)
        self.assertIn("a", ready)
        for _ in range(10):
            lease = self.pool.try_acquire()
            self.assertIsNotNone(lease)
            self.addCleanup(lease.close)

    def test_hold_blocks_selection_and_empty_input_is_invalid(self):
        self.pool.pause()
        ready = {"a": ReviewOrder.from_prompt("a", [1], "review")}
        self.assertIsNone(try_admit(ready, self.pool, lambda _: True))
        self.assertIn("a", ready)
        with self.assertRaises(ValueError):
            ReviewOrder.from_prompt("a", [1], "")
