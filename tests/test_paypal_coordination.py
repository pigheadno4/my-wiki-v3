from dataclasses import replace
from pathlib import Path
import unittest

from scripts.paypal_claim_review import Assignment, Claim, prepare_claims
from scripts.paypal_incremental_review import IncrementalReview
from scripts.paypal_ingest_review import digest, fingerprint
from scripts.paypal_query_evidence import Guide, linked_guides
from scripts.paypal_selective_evidence import assemble, reviewed, select_links


class IncrementalTests(unittest.TestCase):
    def setUp(self):
        self.orders = {"a":"A", "b":"B", "c":"C"}
        self.q = IncrementalReview(self.orders)
        self.docs = {"x":"First", "y":"Second"}
        self.receipts = {}
        self.matches = {}

    def item(self, g, target, readers):
        return dict(order=self.orders[g], report=g, consumer=g, target=target,
                    baseline=digest(self.docs[target]), readers=readers,
                    instructions=g, missing=[], evidence=["a reference"])

    def put(self, g, *items):
        self.receipts[g] = fingerprint(items)
        return self.q.receive(g, self.orders[g], "changes_requested" if items else "approved",
                              items, self.docs, self.matches)

    def finish(self):
        return self.q.reconcile(self.orders, self.docs, self.receipts, self.matches)

    def test_updates_only_affected_targets_and_waits_for_readers(self):
        a, b = self.item("a","x",["a","c"]), self.item("b","y",["b"])
        self.assertFalse(self.put("a",a)["ready"])
        self.assertEqual(len(self.put("b",b)["ready"]),1)
        self.assertEqual(len(self.put("c")["ready"]),1)
        self.assertEqual(self.q.rebuilt,2)
        self.assertEqual(self.finish()[1],prepare_claims([a,b],self.docs,{}))

    def test_late_assignment_replaces_provisional_work_and_can_split(self):
        a, b = self.item("a","x",["a"]), self.item("b","x",["b"])
        old, = self.put("a",a)["ready"]
        rev = self.q.work[old]["revision"]
        claim = Claim.locate("x","First","purchase","US",(1,))
        self.matches = {g:Assignment(claim,"same claim") for g in ("a","b")}
        result = self.put("b",b)
        self.assertEqual(result["withdrawn"],[rev])
        self.assertEqual(len(result["ready"]),1)
        self.matches = {}
        self.assertEqual(len(self.put("c")["ready"]),2)
        self.assertEqual(self.finish()[1],prepare_claims([a,b],self.docs,{}))

    def test_missing_or_stale_reader(self):
        with self.assertRaisesRegex(ValueError,"unknown reader"):
            self.put("a",self.item("a","x",["a","d"]))
        with self.assertRaises(ValueError):
            self.put("b")

    def test_private_draft_requires_all_readers_and_current_revision(self):
        self.put("a",self.item("a","x",["a","b"]))
        key, = self.q.work
        rev = self.q.work[key]["revision"]
        with self.assertRaisesRegex(ValueError,"not ready"):
            self.q.draft(key,rev)
        self.put("b")
        packet = self.q.draft(key,rev)
        packet["proposals"][0]["instructions"] = "edited locally"
        self.assertEqual(self.q.draft(key,rev)["proposals"][0]["instructions"],"a")
        with self.assertRaisesRegex(ValueError,"obsolete"):
            self.q.draft(key,"old")
        self.put("c")
        self.finish()
        with self.assertRaises(ValueError):
            self.q.draft(key,rev)

    def test_incomplete_pass_and_changed_inputs(self):
        self.put("a",self.item("a","x",["a"]))
        with self.assertRaisesRegex(ValueError,"incomplete"):
            self.finish()
        for what in ("doc","receipt","proposal"):
            self.setUp()
            self.put("a",self.item("a","x",["a"]))
            self.put("b")
            self.put("c")
            if what=="doc":
                self.docs["x"] += "!"
            elif what=="receipt":
                self.receipts["c"] = "bad"
            else:
                next(iter(self.q.work.values()))["readers"] = []
            with self.assertRaises(ValueError):
                self.finish()

    def test_missing_evidence_never_ready(self):
        item = dict(self.item("a","x",["a"]), missing=["raw/missing.md"])
        self.assertFalse(self.put("a",item)["ready"])
        self.put("b")
        self.put("c")
        with self.assertRaises(ValueError):
            self.finish()


class SelectionTests(unittest.TestCase):
    def setUp(self):
        self.text = {}
        def make(name, summary="Limits", rule="The same rule"):
            url = "https://developer.paypal.com/"+name
            src = f"wiki/sources/paypal/source-paypal-portal-{name}.md"
            raw = f"raw/paypal-new/{name}-2026-12-26.md"
            self.text[raw] = f"<!-- Source URL: {url}.md -->\n<!-- Fetched: 2026-12-26 -->\n{rule}\n"
            self.text[src] = (f'---\ntype: source\ncanonical_url: "{url}"\nraw_files:\n'
                              f'  - "{raw[4:]}"\n---\n## Details\n{summary}\n'
                              f'## Raw Sources\n- [[{raw[:-3]}|raw]]\n')
            return Guide(src,digest(self.text[src]),raw,digest(self.text[raw]),url,"2026-12-26")
        self.questions = ["Which limits?"]
        self.owner = make("api")
        self.primary = make("intro","Limits [[source-paypal-portal-api]]")
        self.alt = make("integration")
        self.wrong = make("other",rule="Different operation")
        self.inv = {g.source:g for g in (self.primary,self.owner,self.alt,self.wrong)}
        self.read = self.text.__getitem__
        self.base = {n:digest(t) for n,t in self.text.items() if n not in (self.owner.raw,self.owner.source)}
        _, (self.cite,) = linked_guides(self.primary,self.questions,self.inv.values(),self.read)
        self.key = self.cite["line"], self.owner.source, ""

    def proof(self, alt=None):
        return reviewed(self.primary,self.questions,self.cite,self.owner,"Same operation",(3,),
                        alternate=alt,alternate_lines=(3,) if alt else ())

    def select(self, proof=None, **kw):
        choices = {self.key:proof} if proof else {}
        return select_links(self.primary,self.questions,self.inv,self.read,self.base,choices,**kw)[0]

    def test_retain_raw_and_union_stronger_requests(self):
        full = self.select()
        raw = self.select(self.proof())
        self.assertEqual(set(full),{self.owner.source,self.owner.raw})
        self.assertEqual(set(raw),{self.owner.raw})
        self.assertEqual(self.select(self.proof(self.alt)),{})
        self.assertEqual(assemble(self.base,[raw,full],self.read),full)
        self.assertEqual(self.select(self.proof(),required=[Path(self.owner.source).stem]),full)

    def test_exact_scope_and_identity(self):
        with self.assertRaisesRegex(ValueError,"different rule"):
            self.select(self.proof(self.wrong))
        with self.assertRaisesRegex(ValueError,"changed scope"):
            self.select(replace(self.proof(),owner_lines=(1,)))
        pin = self.proof()
        self.questions = ["Which limits changed?"]
        with self.assertRaisesRegex(ValueError,"changed scope"):
            self.select(pin)

    def test_omitted_alternate_and_body_drift(self):
        self.base.pop(self.alt.raw)
        with self.assertRaisesRegex(ValueError,"absent"):
            self.select(self.proof(self.alt))
        full = self.select()
        self.text[self.owner.raw] += "!"
        with self.assertRaisesRegex(ValueError,"evidence drift"):
            self.select(self.proof())
        with self.assertRaisesRegex(ValueError,"dispatch"):
            assemble(self.base,[full],self.read)

    def test_conflicting_versions_and_unknown_links(self):
        with self.assertRaisesRegex(ValueError,"collision"):
            assemble(self.base,[self.select(),{self.owner.raw:"stale"}],self.read)
        self.inv.pop(self.owner.source)
        with self.assertRaisesRegex(ValueError,"unknown or ambiguous"):
            self.select()

