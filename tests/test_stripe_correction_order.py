"""Keep dated raw authority, physical owners and review dependencies separate."""
from copy import deepcopy
from dataclasses import replace
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import stripe_correction_order as co


class CorrectionOrderTests(unittest.TestCase):
    def setUp(self):
        self.p = "wiki/sources/source-stripe-shared.md"
        self.base = "---\ntype: source\nraw_files:\n  - earlier.md\n---\n\n## Raw Sources\n- [[earlier]]\n"
        self.jobs, self.routes, self.data = {}, {}, {}
        for k in "abc":
            raw = f"raw/stripe-{k}-2026-12-29.md"
            url = f"https://docs.stripe.com/guide?platform={k}"
            text = f"<!-- Source URL: {url} -->\n<!-- Fetched: 2026-12-29 -->\n# Guide\n"
            self.data[raw] = text
            self.jobs[k] = dict(id=k, provider="stripe", title=k, source_target=self.p,
                                raw_path=raw, raw_sha256=co.digest(text), canonical_url=url, concept="stripe-guide")
            self.routes[k] = dict(disposition="source_required", chosen_owner=self.p, concept="stripe-guide")
        self.m = dict(jobs=list(self.jobs.values()), baselines={self.p:co.digest(self.base)}, rules={})
        self.owner = self.plan()
        self.a = self.page("a")
        self.b = self.page("b").replace('  - "stripe-b-2026-12-29.md"',
                                        '  - "stripe-b-2026-12-29.md"\n  - "stripe-a-2026-12-29.md"')
        self.approved = dict(job="a", receipt=dict(job_id="a", source_page=self.a),
                             review=dict(verdict="approved", required_changes=[], review_scope="full"))
        self.pins = dict.fromkeys(("rules","routes","audits","catalog","topics","approvals"), "c"*64)
        self.empty = {k:[] for k in self.jobs}

    def plan(self):
        return co.owners(self.m,self.routes,{self.p:self.base},self.data.__getitem__)[self.p]

    def page(self, k):
        j = self.jobs[k]
        return ('---\ntype: source\ncanonical_url: "'+self.owner.url+'"\nraw_files:\n  - "'
                +j["raw_path"][4:]+'"\n---\n\n## '+co.chapter_title(j)+'\n\n[['+j["raw_path"][:-3]
                +'|Evidence]]\n\n## Raw Sources\n- [['+j["raw_path"][:-3]+'|Captured]]\n')

    def validate(self, **kwargs):
        j = self.jobs["b"]
        order = dict(j,job_id="b",attempt=1,source_baseline=co.digest(self.a))
        args = dict(owner=self.owner,current=self.plan(),job=j,order=order,raw=self.data[j["raw_path"]],
                    predecessor=self.a,approved=self.approved,approval_hash=co.receipt_hash(self.approved),
                    candidate=self.b)
        args.update(kwargs)
        return co.check_order(**args)

    def test_distinct_query_variants_share_page(self):
        self.assertEqual(self.validate(),self.jobs["a"]["canonical_url"])
        self.assertNotEqual(self.validate(candidate=None),self.jobs["b"]["canonical_url"])

    def test_keep_existing_page_url(self):
        self.base=self.base.replace("raw_files:",'canonical_url: "https://docs.stripe.com/original"\nraw_files:')
        self.m["baselines"][self.p]=co.digest(self.base)
        self.assertEqual(self.plan().url,"https://docs.stripe.com/original")

    def test_foreign_url_is_not_a_new_expected_value(self):
        with self.assertRaises(ValueError):
            self.validate(candidate=self.b.replace(self.owner.url, self.jobs["b"]["canonical_url"]))
        with self.assertRaises(ValueError):
            self.validate(candidate=self.b.replace(self.owner.url, "https://docs.stripe.com/wrong"))
        with self.assertRaises(ValueError):
            self.validate(candidate=self.b.replace("raw_files:", "canonical_url: "+self.owner.url+"\nraw_files:"))

    def test_missing_chapter_citation_or_attachment(self):
        for page in (self.b.replace("stripe-b-","stripe-c-",1),
                     self.b.replace("raw/stripe-b-", "raw/stripe-c-",1),
                     self.b.replace("- [[raw/stripe-b-","- [[raw/stripe-a-")):
            with self.assertRaises(ValueError):
                self.validate(candidate=page)

    def test_raw_variant_and_capture_date_are_separate_checks(self):
        text = self.data[self.jobs["b"]["raw_path"]]
        for altered in (text.replace("platform=b","platform=a"), text.replace("12-29","12-28")):
            with self.assertRaises(ValueError):
                co.capture(self.jobs["b"]["canonical_url"],self.jobs["b"]["raw_path"],co.digest(altered),altered)

    def test_predecessor_attachments_survive(self):
        with self.assertRaises(ValueError):
            self.validate(candidate=self.page("b"))

    def test_wrong_predecessor_or_reordered_plan(self):
        with self.assertRaises(ValueError):
            self.validate(approval_hash="0"*64)
        with self.assertRaises(ValueError):
            self.validate(approved=None)
        with self.assertRaises(ValueError):
            self.validate(current=replace(self.owner,order=("b","a","c")))
        with self.assertRaises(ValueError):
            self.validate(predecessor=self.a+"\n")

    def test_ambiguous_identity_does_not_get_default(self):
        self.base=self.base.replace("raw_files:","canonical_url:\nraw_files:")
        self.m["baselines"][self.p]=co.digest(self.base)
        with self.assertRaises(ValueError):
            self.plan()

    def test_owner_and_route_changes_reject_order(self):
        self.routes["c"]["chosen_owner"]="elsewhere"
        with self.assertRaises(ValueError):
            self.plan()
        self.routes["c"]["chosen_owner"]=self.p
        self.base+="changed"
        with self.assertRaises(ValueError):
            self.plan()

    def prepared(self, links=None):
        return co.dependencies({self.p:self.owner},self.empty if links is None else links,self.empty,self.pins)

    def test_transitive_closure_and_reverse_invalidation(self):
        p=self.prepared()
        report=dict(verdict="changes_requested",required_changes=["reason"])
        result=co.affected(p,self.prepared(),report,co.receipt_hash(report),["a"])
        self.assertEqual(result["invalidate"],["c","b","a"])
        self.assertEqual(result["recheck"],["a","b","c"])
        self.assertEqual(result["refresh"],["b","c"])
        self.assertEqual(p["data"]["reopen"]["b"],["b","c"])

    def test_cycles_and_missing_decisions(self):
        for links in ({"a":[],"b":[]}, dict(self.empty,a=["b"]),dict(self.empty,b=["outside"])):
            with self.assertRaises(ValueError):
                self.prepared(links)

    def test_report_and_plan_must_be_current(self):
        p = self.prepared()
        report=dict(verdict="changes_requested",required_changes=["a","b"])
        h=co.receipt_hash(report)
        with self.assertRaises(ValueError):
            co.affected(p,self.prepared(),report,h,[])
        with self.assertRaises(ValueError):
            co.affected(p,self.prepared(),report,"stale",["a"])
        changed=deepcopy(p)
        changed["data"]["reopen"]["a"].pop()
        with self.assertRaises(ValueError):
            co.affected(changed,self.prepared(),report,h,["a"])
        self.assertEqual(co.affected(p,self.prepared(),report,h,[],topic_only=True)["requests"],["a","b"])


if __name__=="__main__":
    unittest.main()
