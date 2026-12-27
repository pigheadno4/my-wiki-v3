"""S46 holds historical decisions fixed. Only its local checks and schedule are replayed."""

from copy import deepcopy
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

RUN = Path(__file__).parent / "runs" / "2026-12-26-s46-coordinator"
spec = spec_from_file_location("s46_replay", RUN / "replay.py")
pilot = module_from_spec(spec)
sys.path.insert(0, str(RUN))
spec.loader.exec_module(pilot)
from timing import routing, trace


class S46ReplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        original = pilot.load

        def before_only(path):
            if (path.parent != pilot.GEN / "attempts" and
                    path != pilot.GEN / "manifest.json"):
                raise AssertionError("Read outside pre-merge input " + str(path))
            return original(path)

        with patch.object(pilot, "load", before_only):
            _, inputs, cls.index, cls.groups, cls.frozen, cls.ready, _ = pilot.prepare()
        assert len(inputs) == 73
        cls.events = [pilot.json.loads(x) for x in (pilot.S46 / "events.jsonl").read_bytes().splitlines()]
        cls.start = pilot.load(pilot.S46 / "activation-validation.json")["start"]
        cls.key = pilot.load(RUN / "grading.json")
        audit = pilot.load(pilot.MERGE / "independent-merge-audit.json")
        cls.rejected = {g["target"]: r for g in audit["groups"] for r in g["prior_reviews"]
                        if r["verdict"] == "changes_requested"}

    def test_all_comparisons_are_early_and_depend_on_both_sides(self):
        found, negatives = pilot.grade(self.index, self.groups, self.key, self.rejected)
        self.assertEqual((len(found), negatives), (6, 12))
        end = next(e["time"] for e in self.events if e["op"] == "sources_end")
        self.assertTrue(all(self.ready[i["dependency"]] < end for i in found))

    def test_bad_locator_does_not_score(self):
        altered = deepcopy(self.groups)
        altered[0]["evidence"][0]["lines"] = [(1, 1)]
        with self.assertRaisesRegex(ValueError, "locator"):
            pilot.grade(self.index, altered, self.key, self.rejected)

    def test_right_count_but_wrong_support_does_not_score(self):
        altered = deepcopy(self.groups)
        altered[-1]["evidence"].pop()
        with self.assertRaisesRegex(ValueError, "Wrong pair"):
            pilot.grade(self.index, altered, self.key, self.rejected)

    def test_timing_respects_all_releases_and_audit_barrier(self):
        out = routing(self.events, trace(self.events), 10, self.start)
        self.assertEqual((len(out["schedule"]), out["peak"], out["checks_moved"]), (37, 10, 7))
        self.assertTrue(all(x["new_start"] >= x["approved"] for x in out["schedule"]))
        self.assertLess(out["new_completion"], out["audit_end"])
        self.assertAlmostEqual(out["saving"], out["old_completion"] - out["audit_end"], places=3)

    def test_late_coverage_stays_on_critical_path(self):
        delayed = routing(self.events, trace(self.events), 10, self.start, poll=40)
        self.assertGreater(delayed["new_completion"], delayed["audit_end"])
        self.assertAlmostEqual(delayed["saving"], delayed["old_completion"] - delayed["new_completion"], places=3)

    def test_missing_completion_and_unexpected_capacity_events_fail(self):
        for bad in (self.events[:-1] + [dict(op="timeout", time=self.start)],
                    [e for e in self.events if e.get("kind") != "coverage-review"]):
            with self.assertRaises(ValueError):
                trace(bad)
