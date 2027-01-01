from dataclasses import replace
import unittest

from scripts.paypal_claim_review import (
    Assignment, Claim, check_resolution, prepare_claims, reconcile_claims,
)
from scripts.paypal_ingest_review import digest
from scripts.paypal_query_evidence import Guide, linked_guides


class ClaimTests(unittest.TestCase):
    def setUp(self):
        self.page = {"a": "Old rule\nA different rule", "b": "Old rule\nA different rule"}
        self.claim = Claim.locate("a", self.page["a"], "currency", "buyer, SDK v6", (1,))
        self.assign = {k: Assignment(self.claim, "Same dated requirement", k + " detail")
                       for k in ("one", "two")}
        self.items = [dict(report=k, consumer=k, target="a", order=k, readers=[k],
                           instructions=k, evidence=[k], missing=[], baseline=digest(self.page["a"]))
                      for k in self.assign]
        self.board = {"a": dict(reports=["one","two"], readers=["one","two"],
                                groups=["one","two"], missing=[])}
        self.work = prepare_claims(self.items, self.page, self.assign)

    def test_retains_both_reporters_and_distinct_obligations(self):
        u, = reconcile_claims(self.board, self.items, self.page, self.assign, self.work).values()
        self.assertEqual(u["consumers"], ["one","two"])
        self.assertEqual(u["obligations"]["two"]["additional"], "two detail")
        self.assertTrue(u["differing_advice"] and u["for_review_only"])
        args = u, u["revision"], {"one":"A","two":"B"}, ["one","two"], "manual proposal"
        extras = {"one":"Version corrected", "two":"Buyer role corrected"}
        check_resolution(*args, additional=extras, rationale="Preserve both qualified cases")
        with self.assertRaisesRegex(ValueError, "additional"):
            check_resolution(*args, additional={"one":"done"}, rationale="reviewed")
        with self.assertRaisesRegex(ValueError, "differing advice"):
            check_resolution(*args, additional=extras)

    def test_separate_without_assessment_or_when_scope_differs(self):
        self.assertEqual(len(prepare_claims(self.items, self.page, {})), 2)
        for other in (replace(self.claim, scope="seller, SDK v5"),
                      Claim.locate("a", self.page["a"], "currency", self.claim.scope, (2,))):
            updated = dict(self.assign, two=Assignment(other, "Separate"))
            self.assertEqual(len(prepare_claims(self.items, self.page, updated)), 2)

    def test_drift_lost_or_duplicate_report(self):
        for items in (self.items[:1], self.items * 2, [self.items[0],dict(self.items[1], target="b")],
                      [self.items[0],dict(self.items[1], evidence=["changed"])],
                      [self.items[0],dict(self.items[1], missing=["uncertain"])], self.items[::-1]):
            with self.assertRaises(ValueError):
                reconcile_claims(self.board, items, self.page, self.assign, self.work)
        with self.assertRaises(ValueError):
            prepare_claims(self.items, {"a":"new"}, self.assign)

    def test_late_conflict_prevents_old_resolution(self):
        old, = prepare_claims(self.items[:1], self.page, self.assign).values()
        new, = self.work.values()
        for rev, notes, readers in [(old["revision"], {"one":"done"}, ["one"]),
                                    (new["revision"], {"one":"done"}, ["one","two"]),
                                    (new["revision"], {"one":"done","two":"done"}, ["one"])]:
            with self.assertRaises(ValueError):
                check_resolution(new, rev, notes, readers, "draft")


class QualificationTests(unittest.TestCase):
    def setUp(self):
        self.text = {}
        def guide(name, body):
            url = "https://developer.paypal.com/" + name
            source = "wiki/sources/paypal/source-paypal-portal-" + name + ".md"
            raw = "raw/paypal-new/" + name + "-2026-12-26.md"
            self.text[raw] = f"<!-- Source URL: {url}.md -->\n<!-- Fetched: 2026-12-26 -->\nBody\n"
            self.text[source] = (f'---\ntype: source\ncanonical_url: "{url}"\nraw_files:\n'
                                 f'  - "{raw[4:]}"\n---\n## Overview\n{body}\n'
                                 f'## Raw Sources\n- [[{raw[:-3]}|link]]\n')
            return Guide(source, digest(self.text[source]), raw, digest(self.text[raw]), url, "2026-12-26")
        self.primary = guide("a", "US only. [[source-paypal-portal-b#Overview|guide]] "
                            "[[source-paypal-portal-b]]\n## Related\n[[source-paypal-portal-c]]")
        self.other = guide("b", "US dollars only. [[source-paypal-portal-a]]")
        self.inventory = [self.primary, self.other]

    def test_deduplicated_with_locators_and_no_recursive_guess(self):
        files, cites = linked_guides(self.primary, ["How?"], self.inventory, self.text.__getitem__)
        self.assertEqual(files, {k:self.text[k] for k in (self.other.source, self.other.raw)})
        self.assertEqual(len(cites), 2)

    def test_missing_date_alias_anchor_and_duplicate(self):
        for choices in ([], [self.other]*2, [replace(self.other, day="2026-07-15")],
                        [replace(self.other, url=self.primary.url)], [replace(self.other, raw_hash="old")]):
            with self.assertRaises(ValueError):
                linked_guides(self.primary, ["Limits?"], [self.primary]+choices, self.text.__getitem__)
        for update in (lambda s:s.replace("## Overview","## Missing"),
                       lambda s:s.replace("canonical_url:", "alternate:"),
                       lambda s:s.replace("-26.md", "-28.md")):
            docs = dict(self.text)
            docs[self.other.source] = update(docs[self.other.source])
            bad = replace(self.other, source_hash=digest(docs[self.other.source]))
            with self.assertRaises(ValueError):
                linked_guides(self.primary, ["Limits?"], [self.primary,bad], docs.__getitem__)

