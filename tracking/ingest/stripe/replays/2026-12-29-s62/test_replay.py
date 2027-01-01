"""Negative controls. Only change in-memory copies of the saved evidence."""
import copy
import json
import unittest

from capture import CONTROL, HERE, read
import preflight
import replay
import timing
import verify


class ReplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = read(CONTROL/"manifest.json")
        cls.jobs = {j["id"]:j for j in cls.manifest["jobs"]}
        cls.records = {k:read(CONTROL/"reviews"/(k+".json")) for k in cls.jobs}
        cls.control = read(HERE/"control.json")
        cls.snapshot = replay.archived("snapshot.json.gz")
        cls.plan = read(CONTROL/"close-plan.json")
        cls.matches = read(CONTROL/"matches-all.json")
        cls.linked = read(CONTROL/"linked.json")
        cls.events = [json.loads(s) for s in (CONTROL/"events.jsonl").read_text().splitlines()]
        cls.base = replay.documents(cls.manifest,cls.plan,cls.snapshot,cls.matches,cls.linked,cls.jobs)
        cls.orders = preflight.placements(cls.jobs,cls.base,cls.records,read(CONTROL/"routing-decisions.json"))

    def test_capture_identity(self):
        jobs = copy.deepcopy(self.jobs)
        jobs["S0520"]["canonical_url"] += "?variant=other"
        with self.assertRaisesRegex(ValueError,"URL"):
            replay.documents(self.manifest,self.plan,self.snapshot,self.matches,self.linked,jobs)

    def test_baseline_drift(self):
        snapshot = dict(self.snapshot,base=dict(self.snapshot["base"]))
        snapshot["base"]["wiki/stripe-index.md"] += "\n"
        with self.assertRaisesRegex(ValueError,"baseline"):
            replay.documents(self.manifest,self.plan,snapshot,self.matches,self.linked,self.jobs)

    def test_lost_merge_request(self):
        records = dict(self.records,S0589=copy.deepcopy(self.records["S0589"]))
        records["S0589"]["merge/1/reviewer/answer.json"]["required_changes"].pop()
        with self.assertRaisesRegex(ValueError,"request delivery"):
            verify.returns(records,self.control)

    def test_edited_packet(self):
        snapshot = copy.deepcopy(self.snapshot)
        snapshot["packets"]["S0589/2"]["proof"]["S0589"]["chapter"] += " Unreviewed."
        with self.assertRaisesRegex(ValueError,"S0589/2"):
            verify.versions(snapshot,self.jobs,self.records,self.plan)

    def test_altered_receipt(self):
        rec = copy.deepcopy(self.records["S0520"])
        rec["source/1/receipt.json"]["source_page"] += "\n"
        with self.assertRaisesRegex(ValueError,"S0520/1"):
            verify.submissions(self.jobs,dict(self.records,S0520=rec),self.plan,self.control)

    def test_changed_approved_answer(self):
        rec = copy.deepcopy(self.records["S0413"])
        rec["source/approved.json"]["body"]["answers"][0] = "Unreviewed."
        with self.assertRaisesRegex(ValueError,"S0413"):
            verify.answers(self.jobs,dict(self.records,S0413=rec),self.snapshot,self.manifest["audit_job_ids"])

    def test_lost_raw_coverage(self):
        rec = copy.deepcopy(self.records["S1015"])
        rec["coverage/1/auditor/answer.json"]["checks"].pop()
        with self.assertRaisesRegex(ValueError,"S1015"):
            verify.answers(self.jobs,dict(self.records,S1015=rec),self.snapshot,self.manifest["audit_job_ids"])

    def test_lost_fixed_audit(self):
        rec = copy.deepcopy(self.records["S2621"])
        rec.pop("route-audit/approved.json")
        with self.assertRaisesRegex(ValueError,"S2621"):
            verify.answers(self.jobs,dict(self.records,S2621=rec),self.snapshot,self.manifest["audit_job_ids"])

    def test_changed_actual_prompt(self):
        snap = dict(self.snapshot,supplements=dict(self.snapshot["supplements"]))
        snap["supplements"]["S2534/4/reviewer"] += "extra"
        with self.assertRaisesRegex(ValueError,"prompt"):
            preflight.inspect(self.jobs,self.records,snap,self.orders)

    def test_missing_release(self):
        with self.assertRaises(ValueError):
            timing.trace(self.events[:-1],self.records,self.control)

    def test_overbooking(self):
        with self.assertRaisesRegex(ValueError,"lease count"):
            timing.metrics({i:(0,1) for i in range(11)})

    def test_no_eligibility(self):
        calls = timing.trace(self.events,self.records,self.control)
        projected, opens = timing.schedule(calls,self.jobs,self.records,{})
        self.assertFalse(opens)
        self.assertEqual(timing.metrics(calls), timing.metrics(projected))

    def test_missing_prerequisites_and_duplicate_delivery(self):
        flags = preflight.inspect(self.jobs,self.records,self.snapshot,self.orders)
        for n in (2,3,4):
            item = flags["evidence"]["S2534/"+str(n)]
            self.assertEqual(item["original_parity"],n==4)
            self.assertEqual(item["duplicate"],n==4)
            self.assertEqual(item["replayed_lines"],list(range(7,30)))


if __name__=="__main__":
    unittest.main()
