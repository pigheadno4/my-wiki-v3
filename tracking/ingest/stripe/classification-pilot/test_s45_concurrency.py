"""Saved S45 source trace and queue invariants. No live services or wiki reads."""

from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import unittest


HERE = Path(__file__).resolve().parent
S45 = HERE.parent / "stripe-campaign-45"
spec = spec_from_file_location("s45_timing", HERE / "runs/2026-12-22-s45-concurrency/timing.py")
timing = module_from_spec(spec)
spec.loader.exec_module(timing)


def step(seconds, status="returned"):
    return {"seconds": seconds, "status": status}


class ConcurrencyTests(unittest.TestCase):
    def test_destination_stays_reserved_for_review(self):
        chains = {"a": [step(3), step(7)], "b": [step(9)], "c": [step(4)]}
        run, rows = timing.schedule(chains, 2)
        self.assertEqual(run["seconds"], 13)
        self.assertEqual([r[2] for r in rows if r[0] == "c"], [9])
        self.assertEqual(run["summed_call_seconds"], 23)

    def test_fallback_drains_before_retry(self):
        chains = {"a": [step(1, "timeout"), step(2)], "b": [step(3)],
                  "c": [step(5)], "d": [step(4)]}
        run, rows = timing.schedule(chains, 3, fallback=1)
        self.assertEqual(rows[3], ("a", 1, 5, 7, 1))
        self.assertEqual(run["seconds_above_limit_while_draining"], 2)
        self.assertEqual(run["seconds"], 11)

    def test_invalid_service_time_or_limit(self):
        for slots, delay in ((0, 1), (8, 0), (10, float("nan"))):
            with self.assertRaises(ValueError):
                timing.schedule({"job": [step(delay)]}, slots)

    def test_pinned_trace_and_missing_retry(self):
        events = [json.loads(x) for x in (S45 / "events.jsonl").read_text().splitlines()]
        manifest = json.loads((S45 / "source-generation/manifest.json").read_bytes())
        chains = timing.trace(events, manifest)
        stats, schedules = timing.estimate(chains, json.loads((S45 / "metrics.json").read_bytes()))
        self.assertEqual(len(chains), 93)
        self.assertLess(abs(stats["signed_fallback_error_s"]), 1)
        for schedule in schedules.values():
            self.assertEqual(len(schedule), 201)
            self.assertEqual({(key, n) for key, n, *_ in schedule},
                             {(k, n) for k, calls in chains.items() for n in range(len(calls))})
        retry = next(e for e in events if e.get("kind") == "source" and
                     e.get("order", "").endswith("worker-connection-2"))
        retry["order"] += "-wrong"
        with self.assertRaisesRegex(ValueError, "Retry pairing"):
            timing.trace(events, manifest)
