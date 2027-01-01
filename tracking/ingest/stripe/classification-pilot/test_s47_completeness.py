"""Test source checks, early warning evidence and the S47 timing bounds."""
from copy import deepcopy
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

RUN = Path(__file__).parent / "runs" / "2026-12-26-s47-completeness"
sys.path.insert(0, str(RUN))
spec = spec_from_file_location("s47_replay", RUN / "replay.py")
pilot = module_from_spec(spec)
spec.loader.exec_module(pilot)
from grading import grade
from schedule import eligible_overlap, estimate


class S47Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        original = pilot.load

        def worker_inputs_only(path):
            if path.name != "manifest.json" and path.parent.name != "attempts":
                raise AssertionError("Unexpected grading data " + str(path))
            result = original(path)
            if path.parent.name == "attempts":
                result.pop("accepted")
                # Expose only the uncorrected approvals for the source regressions.
                if path.parent.parent == pilot.GEN:
                    result["attempts"] = {k: a for k, a in result["attempts"].items()
                                          if a["worker"]["call"]["start"] < cls.end}
            return result

        cls.events = pilot.events(pilot.CONTROL)
        cls.end = next(e["time"] for e in cls.events if e["op"] == "sources_end")
        with patch.object(pilot, "load", worker_inputs_only):
            cls.frozen, _, cls.initial, _, cls.current, cls.old = pilot.detect()
        cls.stats = pilot.load(pilot.CONTROL / "metrics.json")

    def test_without_answer_keys_or_audit_repairs(self):
        self.assertEqual(pilot.record_hash(self.frozen), pilot.pin(RUN / "detection.json"))
        result, _, targets, repairs = grade(self.frozen, self.initial, deepcopy(self.current), self.old)
        self.assertEqual([len(result["audit_cases"]), len(result["merges"]["matched"]),
                          len(result["regression"]["matched"])], [2, 2, 6])
        self.assertEqual([result[area]["withdrawal_tests"] for area in ("merges", "regression")], [4, 12])
        self.assertEqual((len(repairs), len(targets)), (2, 7))
        self.assertEqual(result["final_clear"], dict(classification=100, source=93))

    def test_swapping_errors_does_not_preserve_score(self):
        changed = deepcopy(self.frozen)
        for alert in changed["early"]["findings"]:
            if alert["stage"] == "source" and alert["findings"][0]["kind"] == "actor":
                alert["findings"][0]["lines"] = [1]
        with self.assertRaisesRegex(ValueError, "Unsubstantiated"):
            grade(changed, self.initial, deepcopy(self.current), self.old)

    def test_incomplete_group_even_when_two_claims_remain(self):
        changed = deepcopy(self.frozen)
        group = next(c for c in changed["S47"]["candidates"] if c["kind"] == "timing")
        group["evidence"].pop()
        with self.assertRaisesRegex(ValueError, "Wrong sources"):
            grade(changed, self.initial, deepcopy(self.current), self.old)

    def test_wrong_placement_fails(self):
        changed = deepcopy(self.frozen)
        changed["S47"]["proposals"][0]["targets"][0] = "another-topic"
        with self.assertRaisesRegex(ValueError, "Missing dependency"):
            grade(changed, self.initial, deepcopy(self.current), self.old)

    def test_last_contributor_bounds_single_coordinator(self):
        self.assertEqual(eligible_overlap([90, 95], 100, 20), 10)
        self.assertEqual(eligible_overlap([110, 95], 100, 20), 5)
        timeline = estimate(self.events, self.stats, self.frozen, dict(added_median_ms=100))
        for scenario in timeline["same_calls"]:
            self.assertEqual(scenario["coordinator_seconds"], self.stats["coordinator_seconds"])
            self.assertLessEqual(scenario["moved_seconds"], max(timeline["seconds_left_in_drafting"].values()))
            self.assertAlmostEqual(scenario["total_seconds"] - scenario["merge_seconds"],
                                   self.stats["elapsed_seconds"] - timeline["observed"]["merge_seconds"] + .1,
                                   places=3)
        self.assertGreater(timeline["audit_seconds"], timeline["after_fixed_sample_seconds"])
        self.assertEqual(timeline["observed"]["retries"], 10)
        self.assertAlmostEqual(timeline["same_calls"][0]["saving_seconds"], -.1)

    def test_checkpoint_hash_required(self):
        from restore import checkpoint
        with self.assertRaisesRegex(ValueError, "Checkpoint drift"):
            checkpoint("wiki/log.md", "invalid")
