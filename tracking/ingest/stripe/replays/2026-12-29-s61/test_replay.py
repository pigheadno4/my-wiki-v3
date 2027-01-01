"""Negative controls for S61 replay. Run locally with Python -B."""
from copy import deepcopy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from replay import (CONTROL, HERE, answers, compare, decisions, gzip, installed_bytes, json,
                    ranking, read, returns, route, sha, split, trace, versions)


class Replay(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.frozen = read(HERE/"control.json")
        cls.snapshot = json.loads(gzip.decompress((HERE/"snapshot.json.gz").read_bytes()))
        cls.manifest = read(CONTROL/"manifest.json")
        cls.jobs = {j["id"]: j for j in read(CONTROL/"effective-order.json")["jobs"]}
        cls.sample = cls.manifest["audit_job_ids"]
        cls.plan = read(CONTROL/"close-plan.json")
        cls.records = {k: read(CONTROL/"reviews"/(k+".json")) for k in cls.jobs}
        cls.classes = read(CONTROL/"classification-plan.json")
        cls.events = [json.loads(s) for s in (CONTROL/"events.jsonl").read_text().splitlines()]
        cls.calls = trace(cls.events, cls.records, cls.frozen)
        cls.packets = route(cls.manifest, cls.classes, cls.snapshot["base"], True)[0]

    def test_protected_and_direct_slots_do_not_move(self):
        order = list(split(self.calls))
        priority = ranking(order, self.classes, self.sample, self.packets)
        for k in self.classes["ownership_audits"] + self.sample + self.classes["direct"]:
            self.assertEqual(priority.index(k), order.index(k))
        changes = [read(p) for p in sorted((CONTROL/"amendments").glob("*/decision.json"))]
        replay = compare(self.calls, priority, self.packets, changes)
        live = replay["recorded"]
        simulated = replay["extra_seconds_per_first_call"]["0"]
        self.assertEqual(live["call_seconds"], simulated["call_seconds"])
        self.assertEqual((live["calls"], simulated["calls"], simulated["peak"]), (405,405,10))
        self.assertLess(simulated["overview"]["first"], live["overview"]["first"])
        self.assertGreaterEqual(replay["original_coverage_floor"]["overview"]["coverage"],
                                live["overview"]["coverage"])

    def test_missing_release_blocks_replay(self):
        with self.assertRaises(ValueError):
            trace(self.events[:-1], self.records, self.frozen)

    def test_earlier_coverage_cannot_drop_custom_reasons(self):
        packets = deepcopy(self.packets)
        del packets["S1140"]["overview"]["29"]
        with self.assertRaises((ValueError, KeyError)):
            decisions(packets, self.records, self.classes["ownership_audits"])

    def test_omitted_id_rule_is_required(self):
        packets = deepcopy(self.packets)
        ref = next(r for r in packets["S3795"]["references"].values() if "147" in r["lines"])
        del ref["lines"]["147"]
        with self.assertRaises(ValueError):
            decisions(packets, self.records, self.classes["ownership_audits"])

    def test_dropped_request_rejected(self):
        records = deepcopy(self.records)
        records["S3795"]["merge/1/attached.json"]["tasks"].clear()
        with self.assertRaises(ValueError):
            returns(records, self.frozen)

    def test_missing_original_worker_rejected(self):
        records = deepcopy(self.records)
        item = next(v for v in read(CONTROL/"returns.json") if v["phase"] == "source")
        k, n = item["owner"], item["attempt"]
        records[k][f"source/{n}/worker/answer.json"] = records[k][f"source/{n+1}/worker/answer.json"]
        with self.assertRaises(ValueError):
            returns(records, self.frozen)

    def test_revised_packet_cannot_replace_first_review(self):
        snapshot = deepcopy(self.snapshot)
        snapshot["packets"]["S3795/1"] = snapshot["packets"]["S3795/2"]
        with self.assertRaises(ValueError):
            versions(snapshot, self.jobs, self.records, self.plan)

    def test_altered_answer_is_rejected(self):
        records = deepcopy(self.records)
        records["S1140"]["source/approved.json"]["body"]["answers"][1] = "changed"
        with self.assertRaises(ValueError):
            answers(self.jobs, records, self.plan, self.sample)

    def test_new_log_entry_never_masks_changes_to_history(self):
        original = b"# Wiki Log\n\n## [2026-12-30] ingest | Stripe S61 documentation refresh\n\nA\n"
        appended = original.replace(b"# Wiki Log", b"# Wiki Log\n\n## [later] update\n\nB")
        self.assertTrue(installed_bytes("wiki/log.md", appended, sha(original)))
        for path, text in (("wiki/log.md", appended+b"x"), ("other.md", appended)):
            with self.assertRaises(ValueError):
                installed_bytes(path, text, sha(original))


if __name__ == "__main__":
    unittest.main()
