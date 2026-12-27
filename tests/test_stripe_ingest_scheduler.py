"""Exercise the three scheduling failures observed in S42."""

import os
import sys
import tempfile
import time
import unittest
from unittest.mock import patch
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

    def test_inherited_pipes_are_bounded_even_after_leader_exits(self):
        code = """import os, subprocess, sys
helper = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(2)"])
with open("ids", "w") as f:
    print(os.getpid(), helper.pid, file=f)
os._exit(0)
"""
        started = time.monotonic()
        with self.assertRaisesRegex(TimeoutError, "deadline"):
            scheduler.run_role([sys.executable, "-c", code], self.root, b"data", deadline=.4)
        leader, helper = map(int, (self.root / "ids").read_text().split())
        self.assertLess(time.monotonic() - started, 1.7)
        with self.assertRaises(ChildProcessError):
            os.waitpid(leader, os.WNOHANG)
        with self.assertRaises(ProcessLookupError):
            os.kill(helper, 0)

    def test_backpressure_and_failed_cleanup_block_retry(self):
        cmd = [sys.executable, "-c", "import time; time.sleep(2)"]
        with self.pool.try_acquire(), patch.object(scheduler, "_group_alive", return_value=True):
            with self.assertRaises(scheduler.CleanupError):
                scheduler.run_role(cmd, self.root, b"x" * 500000, deadline=.12,
                                   cleanup_timeout=.08, pool=self.pool)
        other = scheduler.CallPool(self.root, 10, 8)
        self.assertIsNone(other.try_acquire())
        self.assertTrue((self.root / "HOLD").exists())
        with self.assertRaises(RuntimeError):
            other.restore()

    def test_signal_denial_is_not_proof_of_exit(self):
        with patch.object(os, "killpg", side_effect=[PermissionError(), ProcessLookupError()]):
            self.assertTrue(scheduler._group_alive(1))
            self.assertFalse(scheduler._group_alive(1))

    def test_busy_streams_and_closed_descriptors_cannot_disable_timer(self):
        for script in ("import os\nwhile True: os.write(1,b'x'*4096+b'\\n')",
                       "import os,time; os.close(1); os.close(2); time.sleep(3)"):
            with self.subTest(script=script), self.pool.try_acquire():
                with self.assertRaisesRegex(TimeoutError, "deadline") as caught:
                    scheduler.run_role([sys.executable, "-c", script], self.root, b"", deadline=.12,
                                       pool=self.pool)
                self.assertLess(caught.exception.recovery["elapsed"], 1.5)
                self.assertTrue(self.pool.reduced.exists())

    def test_split_capacity_stream_does_not_accept_partial_success(self):
        script = """import os, time
os.write(1, b'{"type":"error","message":"over')
time.sleep(.04)
os.write(1, b'loaded"}\\n')
time.sleep(3)
"""
        with self.assertRaisesRegex(TimeoutError, "capacity"):
            scheduler.run_role([sys.executable, "-c", script], self.root, b"test", deadline=2)

    def test_preserves_successful_binary_io_and_nonzero_exit(self):
        script = """import os,sys
os.write(2, b'e'*128000)
sys.stdout.buffer.write(sys.stdin.buffer.read())
sys.exit(9)
"""
        data = bytes(range(256)) * 1024
        result = scheduler.run_role([sys.executable, "-c", script], self.root, data, deadline=3)
        self.assertEqual((result.returncode, result.stdout, result.stderr), (9, data, b'e'*128000))
