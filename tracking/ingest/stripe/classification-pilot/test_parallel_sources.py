"""Exercise scheduling constraints without invoking any model or editing the wiki."""

from threading import Barrier, Lock
import unittest

from parallel_sources import run_sources


def path(name):
    return f"wiki/sources/source-{name}.md"


class SchedulingTests(unittest.TestCase):
    def test_four_jobs_overlap_and_each_source_stays_serial(self):
        destinations = {1: "a", 2: "A", 3: "b", 4: "c", 5: "d", 6: "e"}
        first_wave = Barrier(4, timeout=4)
        active = set()
        visits = []
        mutex = Lock()

        def process(job):
            target = destinations[job].lower()
            with mutex:
                self.assertNotIn(target, active)
                self.assertLess(len(active), 4)
                active.add(target)
                visits.append(job)
            if job in (1, 3, 4, 5):
                first_wave.wait()
            with mutex:
                active.remove(target)
            return job

        accepted, failures = run_sources(
            destinations, lambda job: path(destinations[job]), process)
        self.assertFalse(failures, failures)
        self.assertEqual(list(accepted), list(destinations))
        self.assertLess(visits.index(1), visits.index(2))
        self.assertFalse(active)

    def test_unresolved_predecessor_blocks_only_same_target(self):
        started = []

        def process(job):
            started.append(job)
            if job == "first":
                raise ValueError("Review blocked")
            return job

        destinations = {"first": "same", "second": "same", "other": "different"}
        accepted, failures = run_sources(
            destinations, lambda key: path(destinations[key]), process)
        self.assertEqual(accepted, {"other": "other"})
        self.assertEqual(set(failures), {"first", "second"})
        self.assertNotIn("second", started)

    def test_invalid_order_never_starts(self):
        for slots, jobs, destination in [
            (0, ["a"], path), (5, ["a"], path), (4, ["a", "a"], path),
            (4, ["a"], lambda _: "wiki/companies/stripe.md"),
        ]:
            with self.assertRaises(ValueError):
                run_sources(jobs, destination, self.fail, slots=slots)

    def test_pause_prevents_next_assignment(self):
        visited = []

        def check_active():
            if visited:
                raise RuntimeError("paused")

        with self.assertRaisesRegex(RuntimeError, "paused"):
            run_sources(["a", "b"], path, lambda job: visited.append(job) or job,
                        slots=1, check_active=check_active)
        self.assertEqual(visited, ["a"])


if __name__ == "__main__":
    unittest.main()
