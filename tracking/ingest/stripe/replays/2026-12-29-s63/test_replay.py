"""Mutation tests against archived inputs. No generation, installation or archive changes."""
from copy import deepcopy
import gzip
import json
import unittest
from unittest.mock import patch

from capture import CONTROL, HERE, read
import preflight
import stripe_section_review as ss
from stripe_draft_preflight import verify_pair
import timing
import verify


class ReplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s = json.loads(gzip.decompress((HERE/"snapshot.json.gz").read_bytes()))
        cls.control = read(HERE/"control.json")
        m = read(CONTROL/"manifest.json")
        cls.j = {j["id"]:j for j in m["jobs"]}
        cls.r = {k:read(CONTROL/"reviews"/(k+".json")) for k in cls.j}
        cls.pl = read(CONTROL/"placement-orders.json")
        cls.events = [json.loads(s) for s in (CONTROL/"events.jsonl").read_text().splitlines()]
        cls.p = preflight.reservation(m,read(CONTROL/"routing-decisions.json"),
            read(CONTROL/"classification-plan.json")["direct"],read(CONTROL/"matches-all.json"),
            read(CONTROL/"linked.json"),cls.s["base"],cls.j)
        cls.sample = set(m["audit_job_ids"])|{"S2730"}

    def test_one_pool_and_dependency_times(self):
        t = timing.compare(self.events,self.r,self.control,self.p)
        self.assertEqual(t["fastest_smallest"],"4")
        for run in [*t["variants"].values(),t["drain_to_eight_at_split"]]:
            self.assertEqual(run["work_seconds"],t["control"]["work_seconds"])
            for k,item in run["scheduled"].items():
                self.assertLessEqual(item["slot"],run["shared_limit_after_split"])
                self.assertLessEqual(item["owner_slot"],run["owner_cap"])
                self.assertEqual(sorted(item["prerequisites"]),list(self.p.requires(k)))
                self.assertTrue(all(t <= item["proposed"] for t in item["prerequisites"].values()))
        self.assertEqual(self.p.requires("S2825"),("S2824",))
        self.assertIn("S2821",self.p.requires("S2818"))
        self.assertEqual(len(self.p.order),11)

    def test_no_forged_or_missing_session(self):
        self.assertRaises(ValueError,timing.trace,self.events[:-1],self.r,self.control)
        events = self.events.copy()
        events[0] = events[0] | {"prompt":"substituted"}
        self.assertRaises(ValueError,timing.trace,events,self.r,self.control)

    def test_missing_sibling_or_changed_input(self):
        jobs = self.j.copy()
        k = "S2825"
        jobs[k] = jobs[k] | {"title":"Changed"}
        def make(jobs):
            return {k:preflight.chapter(jobs[k],self.r[k]["source/approved.json"]["body"])
                    for k in self.p.order}
        def assemble(jobs,parts):
            pins = {x:ss.fingerprint([self.p.version,jobs[x],s]) for x,s in parts.items()}
            return ss.assemble(self.p,self.p,self.s["base"][self.p.owner],jobs,parts,pins)
        self.assertRaises(ValueError,assemble,jobs,make(jobs))
        parts = make(self.j)
        del parts[k]
        self.assertRaises(ValueError,assemble,self.j,parts)

    def test_evidence_pair_required_in_both_prompts(self):
        block = self.s["blocks"]["S2718/2"]
        prompts = [self.s["actual"]["S2718/2/"+role] for role in ("worker","reviewer")]
        verify_pair(block,block,*prompts)
        for role in range(2):
            for replacement in ("",block*2,block.replace("S2661","S2662")):
                invalid = prompts.copy()
                invalid[role] = invalid[role].replace(block,replacement)
                self.assertRaises(ValueError,verify_pair,block,block,*invalid)

    def test_prior_lines_and_owner(self):
        witness = read(CONTROL/"disputes-prior.json")
        corrupt = deepcopy(witness)
        corrupt["S2984"]["lines"]["7"] += " altered"
        actual = self.s["packets"]["S2968/1"]["proof"]["S2980"]
        def read_altered(p):
            return corrupt if p.name=="disputes-prior.json" else read(p)
        with patch.dict(actual,{"earlier_december_captures":corrupt}),patch.object(preflight,"read",read_altered):
            self.assertRaisesRegex(ValueError,"prior passage mismatch",preflight.feedback,
                                   self.r,self.j,self.s["base"],self.pl,self.s)
        base = dict(self.s["base"])
        base[witness["S2984"]["owner"]] += "\n"
        self.assertRaisesRegex(ValueError,"stale prior owner",preflight.feedback,self.r,self.j,base,self.pl,self.s)

    def test_changed_answer(self):
        records = self.r | {"S2795":deepcopy(self.r["S2795"])}
        records["S2795"]["source/approved.json"]["body"]["answers"][0] += " altered"
        self.assertRaisesRegex(ValueError,"S2795 factual review",verify.answers,
                               self.j,records,self.s,self.sample)

    def test_missing_review_and_reverted_correction(self):
        for k,phase in (("S2795","source"),("S2628","merge")):
            records = self.r | {k:deepcopy(self.r[k])}
            del records[k][phase+"/1/reviewer/answer.json"]
            self.assertRaisesRegex(ValueError,"request delivery",verify.returns,records,self.control)
        reports = verify.returns(self.r,self.control)
        records = self.r | {"S2795":deepcopy(self.r["S2795"])}
        r = records["S2795"]
        r["source/approved.json"]["body"]["answers"][0] = r["source/1/worker/answer.json"]["answers"][0]
        self.assertRaisesRegex(ValueError,"unchanged answer",verify.affected_fields,records,reports)

    def test_missing_combined_review_input(self):
        altered = self.s | {"packets":dict(self.s["packets"])}
        p = "S2628/3"
        altered["packets"][p] = altered["packets"][p] | {"proof":{}}
        self.assertRaisesRegex(ValueError,p,verify.versions,altered,self.j,self.r,read(CONTROL/"close-plan.json"))


if __name__=="__main__":
    unittest.main()
