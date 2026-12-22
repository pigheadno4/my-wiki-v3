"""Exercise the three scheduling failures observed in S42."""

import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from scripts import stripe_ingest_scheduler as scheduler


class SchedulerTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.pool = scheduler.CallPool(self.root, 10, 8)

    def acquire(self, pool):
        slot = pool.try_acquire()
        if slot is not None:
            self.addCleanup(slot.close)
        return slot

    def test_retired_slots_still_count_until_drained(self):
        leases = [self.acquire(self.pool) for _ in range(10)]
        self.assertTrue(all(leases))
        self.assertIsNone(self.acquire(self.pool))
        other = scheduler.CallPool(self.root, 10, 8)
        other.reduce()
        for lease in leases[:2]:
            lease.close()
            self.assertIsNone(self.acquire(self.pool))
        leases[2].close()
        self.assertIsNotNone(self.acquire(self.pool))
        self.assertIsNone(self.acquire(other))
        with self.assertRaises(RuntimeError):
            other.restore()
        for cleanup in leases:
            cleanup.close()

    def test_simultaneous_admission_and_persisted_limit(self):
        self.pool.reduce()
        with ThreadPoolExecutor(max_workers=16) as executor:
            leases = list(executor.map(lambda _: self.pool.try_acquire(), range(24)))
        self.assertEqual(sum(bool(x) for x in leases), 8)
        for lease in leases:
            if lease:
                lease.close()
        self.pool.restore()
        self.assertTrue(all(self.acquire(self.pool) for _ in range(10)))

    def test_ready_successor_precedes_unstarted_work(self):
        q = scheduler.Destinations([("a", "p"), ("b", "Q"), ("c", "P"), ("d", "r")])
        self.assertEqual(q.take(), "a")
        self.assertEqual(q.take(), "b")
        q.finish("a", approved=True)
        self.assertEqual(q.take(), "c")
        self.assertEqual(q.take(), "d")

    def test_failure_blocks_only_its_own_successor(self):
        q = scheduler.Destinations([("a", "p"), ("b", "p"), ("c", "q")])
        self.assertEqual(q.take(), "a")
        q.finish("a", approved=False)
        self.assertEqual(q.take(), "c")
        self.assertIsNone(q.take())
        with self.assertRaises(KeyError):
            q.finish("a", approved=True)

    def test_timeout_reaps_process_before_returning(self):
        cmd = [sys.executable, "-c", "import time; time.sleep(5)"]
        with self.assertRaisesRegex(TimeoutError, "deadline"):
            scheduler.run_role(cmd, self.root, b"prompt", deadline=0.1, poll=0.03)

    def test_capacity_event_stops_an_internal_retry_loop(self):
        code = """import time
print('{"type":"error","message":"Reconnecting... Selected model is at capacity"}', flush=True)
time.sleep(5)"""
        with self.assertRaisesRegex(TimeoutError, "capacity"):
            scheduler.run_role([sys.executable, "-c", code], self.root, b"x", deadline=2, poll=0.06)

    def test_ordinary_role_text_does_not_trigger_backoff(self):
        cmd = [sys.executable, "-c", "import sys; print(len(sys.stdin.buffer.read()),'at capacity')"]
        r = scheduler.run_role(cmd, self.root, b"x" * 250000, deadline=3, poll=0.02)
        self.assertEqual(r.stdout.strip(), b"250000 at capacity")
        self.assertEqual(r.returncode, 0)
