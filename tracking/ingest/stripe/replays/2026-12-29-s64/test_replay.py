"""Negative controls using immutable S64 inputs in memory."""
from copy import deepcopy
import json
import unittest

import prepare
import identity
from capture import CONTROL, pin
import timing
import verify


class ReplayGuards(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.control,cls.snapshot,cls.m,cls.routes,cls.jobs,cls.r = prepare.load()
        cls.p = prepare.frozen_inputs(cls.m,cls.routes,cls.snapshot["base"],cls.r)
        cls.owners,cls.plan = prepare.plan(cls.p)
        cls.events = [json.loads(s) for s in (CONTROL/"events.jsonl").read_text().splitlines()]
        cls.calls = timing.trace(cls.events,cls.r,cls.control)
        cls.reports = verify.returns(cls.r,cls.control)

    def test_first_plan_unchanged_without_rejected_or_later_versions(self):
        subset = {}
        for k,j in self.p["jobs"].items():
            a = self.p["approvals"][k]
            prefix = f'source/{a["attempt"]}/'
            subset[k] = {"source/approved.json":a, **{v:self.r[k][v] for v in
                         [prefix+"receipt.json",prefix+"reviewer/answer.json","route-audit/approved.json"]
                         if v in self.r[k]}}
        reduced = prepare.frozen_inputs(self.m,self.routes,self.snapshot["base"],subset)
        self.assertEqual(prepare.plan(reduced)[1],self.plan)

    def test_no_substitute_for_preview(self):
        changed = dict(self.p,earlier=self.p["earlier"][1:])
        with self.assertRaises(ValueError):
            prepare.plan(changed)

    def test_swapped_current_support(self):
        pins = dict(self.p["pins"], S2473=self.p["pins"]["S4230"])
        with self.assertRaises(ValueError):
            prepare.plan(dict(self.p,pins=pins))

    def test_missing_line_in_shared_packet(self):
        blocks = dict(self.snapshot["blocks"])
        blocks["S4259/3"] = blocks["S4259/3"].replace('"31":','"32":',1)
        with self.assertRaisesRegex(ValueError,"changed supporting evidence"):
            verify.dependencies(self.plan,prepare.plan(self.p)[1],self.r,self.reports,
                                dict(self.snapshot,blocks=blocks),self.calls)

    def test_changed_route(self):
        route = dict(self.routes["S4231"],chosen_owner=self.routes["S4259"]["chosen_owner"])
        with self.assertRaises(ValueError):
            prepare.plan(dict(self.p,routes=dict(self.routes,S4231=route)))

    def test_substituted_candidate_page_url(self):
        for k in ("S4231","S4260"):
            with self.subTest(job=k):
                job = self.jobs[k]
                r = self.r[k]
                owner = self.owners[job["source_target"]]
                text = r["source/2/receipt.json"]["source_page"]
                with self.assertRaises(ValueError):
                    prepare.orders.check_chapter(owner,job,text.replace(owner.url,job["canonical_url"],1))
                order = dict(r["source/2/input.json"],canonical_url=owner.url)
                prior = self.p["approvals"][self.plan["legacy_checks"][k]["predecessor"]]
                with self.assertRaises(ValueError):
                    prepare.orders.check_order(owner,owner,job,order,self.p["texts"][job["raw_path"]],
                        prior["receipt"]["source_page"],approved=prior,approval_hash=pin(prior))

    def test_unrelated_stripe_url_on_real_legacy_predecessors(self):
        foreign = self.jobs["S2390"]["canonical_url"]
        for k in ("S4231","S4260"):
            with self.subTest(job=k):
                j, r = self.jobs[k], self.r[k]
                owner = self.owners[j["source_target"]]
                order = r["source/1/input.json"]
                a = self.p["approvals"][self.plan["legacy_checks"][k]["predecessor"]]
                old = a["receipt"]["source_page"]
                args = (self.p["texts"][j["raw_path"]],old)
                kwargs = dict(approved=a,approval_hash=pin(a))
                good = identity.project(j,order,old,r["source/1/worker/answer.json"])
                expected = prepare.orders.check_order(owner,owner,j,order,*args,
                                                       candidate=good["source_page"],**kwargs)
                self.assertNotIn(foreign,[expected,j["canonical_url"]])
                bad = dict(good,source_page=good["source_page"].replace(expected,foreign,1))
                with self.assertRaisesRegex(ValueError,"owner URL"):
                    prepare.orders.check_order(owner,owner,j,order,*args,candidate=bad["source_page"],**kwargs)
                with self.assertRaisesRegex(identity.ValidationError,"canonical_url"):
                    identity.validate(j,order,bad,expected,False)
                with self.assertRaisesRegex(ValueError,"order or predecessor mismatch"):
                    prepare.orders.check_order(owner,owner,j,dict(order,canonical_url=foreign),*args,**kwargs)

    def test_changed_report(self):
        r = deepcopy(self.r["S4661"])
        r["merge/2/reviewer/answer.json"]["required_changes"].pop()
        with self.assertRaises(ValueError):
            verify.returns(dict(self.r,S4661=r),self.control)

    def test_changed_answer(self):
        r = deepcopy(self.r["S2390"])
        r["source/approved.json"]["body"]["answers"][1] += " Extra."
        with self.assertRaises(ValueError):
            verify.answers(self.jobs,dict(self.r,S2390=r),self.snapshot,self.m["audit_job_ids"])

    def test_old_radar_predecessor(self):
        r = deepcopy(self.r["S4260"])
        r["source/3/input.json"]["source_baseline"] = r["source/2/input.json"]["source_baseline"]
        with self.assertRaisesRegex(ValueError,"stale predecessor"):
            verify.dependencies(self.plan,prepare.plan(self.p)[1],dict(self.r,S4260=r),
                                self.reports,self.snapshot,self.calls)

    def test_early_successor(self):
        calls = dict(self.calls)
        key = ("S4265","source",2,"worker",1)
        calls[key] = (calls[key][0]-10,calls[key][1])
        with self.assertRaisesRegex(ValueError,"stale predecessor"):
            verify.dependencies(self.plan,prepare.plan(self.p)[1],self.r,self.reports,self.snapshot,calls)

    def test_removed_worker_is_not_a_saving(self):
        events = [v for v in self.events if not (v["job"]=="S4231" and v["phase"]=="source"
                  and v["role"]=="worker" and v["attempt"]==1)]
        with self.assertRaisesRegex(ValueError,"coverage"):
            timing.trace(events,self.r,self.control)


if __name__=="__main__":
    unittest.main()
