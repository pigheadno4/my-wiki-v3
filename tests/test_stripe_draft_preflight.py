"""Checks for Stripe drafting during routing and the worker/reviewer evidence handoff."""
from dataclasses import replace
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import stripe_draft_preflight as draft
from stripe_ingest_merge import digest


class DraftPreflightTests(unittest.TestCase):
    def setUp(self):
        self.url = "https://docs.stripe.com/example"
        self.source = "wiki/sources/source-stripe-example.md"
        self.topic = "wiki/concepts/example.md"
        self.page = "# Example\n\n## Rules\n\n- Before\n\n## Later\n\n- Other\n"
        self.raw = "raw/example-2026-12-29.md"
        self.doc = f"<!-- Source URL: {self.url} -->\n<!-- Fetched: 2026-12-29 -->\n\nDetails\n"
        source = ('---\nraw_files:\n  - "example-2026-12-29.md"\n---\n\n'
                  '## December 29, 2026 · New\n\n[[raw/example-2026-12-29|Text]]\n\n'
                  '## Raw Sources\n\n- [[raw/example-2026-12-29|Text]]\n')
        self.files = {self.raw:self.doc, "raw/new.md":self.doc+"Details\n", "new.diff":"+Details",
                      self.source:source, self.topic:self.page}
        self.jobs = [dict(id=k, job_id=k, provider="stripe", source_target=self.source, concept="example",
                          concept_path=self.topic, possible_parents=[], source_paths=self.source,
                          canonical_url=self.url, prior_raw=self.raw, prior_sha256=digest(self.doc),
                          raw_path="raw/new.md", raw_sha256=digest(self.files["raw/new.md"]),
                          diff_path="new.diff", diff_sha256=digest("+Details"), source_sha256=digest(source))
                     for k in ("A","B","C")]
        self.jobs[-1].update(source_target="unresolved",concept_path="unresolved topic")
        self.manifest = dict(jobs=self.jobs, rules={}, selection_sha256="list", authorization_sha256="grant",
                             audit_job_ids=["A"], baselines={self.source:digest(source),self.topic:digest(self.page)})
        self.plan = dict(direct=["B","A"], review_first=["C"])
        self.linked = {k:{"owners":{}} for k in "ABC"}
        self.matches = {k:dict(check_concept=False,proposed_concept="example",matches=[
            dict(prior_raw=self.raw, prior_sha256=digest(self.doc), prior_url=self.url, canonical_url=self.url,
                 same_url=True, query_variant=False, source_baselines={self.source:digest(source)})])
                        for k in "AB"}
        self.matches["C"] = {"matches":[]}
        self.index = "- [[source-stripe-example]]\n"
        self.route = draft.Placement("A",self.topic,digest(self.page),"Rules","append")
        self.update = dict(anchor="## Rules", target_path=self.topic, proposed_markdown="- [[source-stripe-example#New|Example]]")
        self.order = dict(job_id="A",concept="example",concept_baseline=digest(self.page))
        self.approval = dict(job="B",review=dict(verdict="approved",review_scope="full",required_changes=[]),
                             receipt=dict(source_page=source,job_id="B",raw_path=self.raw,raw_sha256=digest(self.doc)))
        self.other = dict(self.jobs[1],raw_path=self.raw,raw_sha256=digest(self.doc))

    def windows(self):
        return draft.direct_windows(self.manifest,self.plan,self.matches,self.linked,self.index,self.files.__getitem__)

    def test_manifest_order_and_recheck(self):
        windows = self.windows()
        self.assertEqual(list(windows),["A","B"])
        self.assertEqual(windows["A"].reasons,())
        self.assertEqual(windows["B"].previous,("A",))
        self.manifest["rules"]["helper"]="changed"
        self.assertNotEqual(windows["A"].version,self.windows()["A"].version)

    def test_unresolved_indirect_dependency(self):
        self.jobs[1]["possible_parents"] = ["unresolved"]
        self.assertIn("unresolved shared dependency", self.windows()["A"].reasons)
        self.assertIn("unknown dependency", self.windows()["B"].reasons)

    def test_possible_parent_overlap(self):
        self.jobs[2]["possible_parents"] = [self.source]
        self.assertTrue(all(w.reasons for w in self.windows().values()))

    def test_pending_audit_blocks_linked_jobs(self):
        self.plan["ownership_audits"] = ["A"]
        self.assertIn("review required", self.windows()["A"].reasons)
        self.assertTrue(self.windows()["B"].reasons)

    def test_duplicate_ownership_and_section_link(self):
        self.index += "- [[source-stripe-example#History]]\n"
        self.assertFalse(self.windows()["A"].reasons)
        self.index += "- [[source-stripe-example|Other]]\n"
        self.assertTrue(self.windows()["A"].reasons)

    def test_variant_and_unknown_source(self):
        self.matches["A"]["matches"][0]["query_variant"] = True
        self.assertTrue(all(w.reasons for w in self.windows().values()))
        self.jobs[0]["source_paths"] = ""
        self.matches["A"]["matches"][0]["query_variant"] = False
        self.assertIn("unverified ownership", self.windows()["A"].reasons)

    def test_drift_and_incomplete_partitions(self):
        for field in ("raw/new.md",self.raw,"new.diff",self.topic,self.source):
            old = self.files[field]
            self.files[field] += "\n"
            with self.assertRaises(ValueError):
                self.windows()
            self.files[field] = old
        self.plan["review_first"] = []
        with self.assertRaises(ValueError):
            self.windows()

    def test_reservations_predecessor_and_fallback(self):
        w = self.windows()["B"]
        ready = dict(approved={"A"},reserved=set(),active=8,limit=10,hold=False,urgent=False,expansion=False)
        self.assertTrue(draft.available(w,w,**ready))
        for change in (dict(approved=set()),dict(reserved={self.source}),dict(approved={"A","B"}),
                       dict(limit=8),dict(limit=11),dict(active=10),dict(urgent=True),dict(expansion=True),dict(hold=True)):
            self.assertFalse(draft.available(w,w,**(ready|change)))
        self.assertFalse(draft.available(w,replace(w,version="stale"),**ready))
        held = replace(w,reasons=("pending",))
        self.assertFalse(draft.available(held,held,**ready))

    def place(self, route=None, **changes):
        return draft.place(route or self.route,self.jobs[0],self.page,self.update|changes)

    def test_wrong_section_or_version(self):
        for change in (dict(anchor="## Later"),dict(target_path="other"),dict(proposed_markdown="- [[missing]]")):
            with self.assertRaises(ValueError):
                self.place(**change)
        with self.assertRaises(ValueError):
            self.place(replace(self.route,version="bad"))

    def test_append_create_and_replace(self):
        self.assertIn("- Before",self.place())
        with self.assertRaises(ValueError):
            self.place(replace(self.route,action="create"))
        create = replace(self.route,action="create",heading="New")
        self.assertIn("\n## New\n",self.place(create,anchor="## New"))
        edit = replace(self.route,action="replace",previous="- Before")
        self.assertNotIn("- Before",self.place(edit))
        with self.assertRaises(ValueError):
            self.place(replace(edit,previous="- Other"))

    def test_duplicate_section_or_row(self):
        for addition in ("\n## Rules\n",self.update["proposed_markdown"]+"\n"):
            self.page += addition
            with self.assertRaises(ValueError):
                self.place(replace(self.route,version=digest(self.page)))
            self.page = self.page[:-len(addition)]

    def passage(self, lines=(4,)):
        stamp = digest(json.dumps(self.approval,ensure_ascii=False,indent=2)+"\n")
        return draft.companion(self.other,self.approval,stamp,lines,self.doc)

    def test_approval_and_numbered_lines(self):
        self.assertEqual(self.passage()["lines"],{"4":"Details"})
        for lines in ([],[0],[5],[4,4],[True]):
            with self.assertRaises(ValueError):
                self.passage(lines)
        self.approval["review"]["required_changes"] = ["Unresolved"]
        with self.assertRaises(ValueError):
            self.passage()

    def test_missing_attachment_or_dated_chapter(self):
        original = self.approval["receipt"]["source_page"]
        for text in (original.split("## Raw Sources")[0],original.replace("December 29","December 28")):
            self.approval["receipt"]["source_page"]=text
            with self.assertRaises(ValueError):
                self.passage()

    def test_required_evidence_and_pair(self):
        packet = self.passage()
        required = {"B":draft.fingerprint(packet)}
        for material in ([],[packet,packet],[packet|{"path":"wrong"}]):
            with self.assertRaises(ValueError):
                draft.shared_block(self.route,self.order,material,required)
        block = draft.shared_block(self.route,self.order,[packet],required)
        self.assertEqual(draft.verify_pair(block,block,"worker"+block,"review"+block),digest(block))
        for pair in ((block,""),(block,block*2),(block.replace("Details","Changed"),block)):
            with self.assertRaises(ValueError):
                draft.verify_pair(block,block,*pair)
        with self.assertRaises(ValueError):
            draft.verify_pair(block,block+"stale",block,block)
        legacy = json.dumps(dict(approval=packet["approval"],passages=packet["lines"]))
        with self.assertRaises(ValueError):
            draft.verify_pair(block,block,legacy+block,block)
