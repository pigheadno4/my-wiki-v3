import unittest

from scripts.stripe_ingest_merge import (
    approved_inputs, dependency_key, digest, exact_insertion, merge_review, navigation_findings,
    prepare_references, reference,
)


class StripeMergeTests(unittest.TestCase):
    def setUp(self):
        base = "https://docs.stripe.com/payments/selector"
        self.url = base + "?payment-ui=embedded-page"
        self.target = base + "?ui=full-page"
        self.raw = (f"<!-- Source URL: {self.url} -->\n# Index\n"
                    f"- [Full page]({base}.md?ui=full-page)\n")
        self.row = dict(job_id="a", raw_sha256=digest(self.raw), canonical_url=self.url,
                        approved_disposition="raw_reference", selector=True, target="wiki/a.md",
                        variant_gaps=[self.target], raw_path="raw/stripe-one.md")
        self.inventory = {self.url}
        self.link = "[[raw/stripe-one|Parent]]"
        self.note = "Selector only. Earlier guidance remains unverified."
        self.before = "---\nraw_files:\n  - old.md\n---\n\n## Raw Sources\n\n- [[old]]\n"

    def route(self, caption="One-time payments"):
        return reference(self.row, self.raw, self.inventory, {self.target: "collection gap"},
                         link=self.link, caption=caption, required_scope=("one-time payments",))

    def test_navigation_retains_scope_and_inventory(self):
        refs = [self.route()]
        result = prepare_references(self.before, refs, self.note)
        self.assertTrue(result.startswith(self.before))
        self.assertEqual(prepare_references(result, refs, self.note), result)
        self.assertFalse(navigation_findings(result, refs, self.note))
        for needle in ("?ui=full-page", "Full page", "uncollected", self.note, "One-time payments"):
            with self.subTest(needle=needle):
                self.assertTrue(navigation_findings(result.replace(needle, "x"), refs, self.note))

    def test_ambiguous_or_stale_routes_block(self):
        with self.assertRaises(ValueError):
            self.route("")
        self.inventory.add(self.target)
        with self.assertRaises(ValueError):
            self.route()
        self.inventory.remove(self.target)
        self.row["raw_sha256"] = "changed"
        with self.assertRaises(ValueError):
            self.route()

    def test_missing_scope_decision_is_not_an_empty_scope(self):
        with self.assertRaises(ValueError):
            reference(self.row, self.raw, self.inventory, {self.target: "collection gap"},
                      link=self.link, required_scope=None)

    def test_duplicate_and_cross_section_links(self):
        refs = [self.route()]
        page = prepare_references(self.before, refs, self.note)
        self.assertTrue(navigation_findings(page + "\n- " + self.link, refs, self.note))
        self.assertTrue(navigation_findings(page.replace("[[old]]", self.link), refs, self.note))
        with self.assertRaises(ValueError):
            prepare_references(self.before, refs * 2, self.note)

    def test_wrong_parent_cannot_borrow_variant(self):
        self.raw = self.raw.replace("/selector.md?", "/other.md?")
        self.row["raw_sha256"] = digest(self.raw)
        with self.assertRaises(ValueError):
            self.route()

    def test_ready_only_in_manifest_order_with_reviewed_hashes(self):
        pins = {"first": "a", "second": "b"}
        got = {"second": dict(job_id="second", verdict="approved", receipt_sha256="b")}
        self.assertIsNone(approved_inputs(pins, got))
        got["first"] = dict(job_id="first", verdict="approved", receipt_sha256="a")
        self.assertEqual([x["job_id"] for x in approved_inputs(pins, got)], list(pins))
        for key, value in (("verdict", "rejected"), ("receipt_sha256", "wrong"), ("job_id", "wrong")):
            with self.assertRaises(ValueError):
                approved_inputs(pins, {**got, "first": {**got["first"], key: value}})

    def test_dependency_boundaries(self):
        data = dict(baseline="base", evidence=["a"], rules="v1", destination="page",
                    facts="dated text", shared="scope", navigation="previous links")
        keys = dependency_key(**data)
        for field in data:
            changed = dependency_key(**{**data, field: "changed"})
            self.assertNotEqual(keys["navigation"], changed["navigation"])
            self.assertEqual(keys["semantic"] == changed["semantic"], field == "navigation")

    def test_exact_copy_alone_cannot_approve_semantic_work(self):
        self.assertEqual(merge_review(exact=True), "mechanical")
        self.assertEqual(merge_review(exact=False), "blocked")
        for flag in ("combined_facts", "new_prose", "warnings", "uncertain"):
            self.assertEqual(merge_review(exact=True, **{flag: True}), "independent")

    def test_unrelated_edits_cannot_hide_behind_a_valid_insertion(self):
        before = self.before + "\n## Sources\n\n- old\n"
        after = before.replace("- old\n", "- new\n\n- old\n")
        self.assertTrue(exact_insertion(before, after, "Sources", "- new"))
        for bad in (after + "extra", after.replace("old.md", "wrong.md"), after.replace("new", "changed")):
            self.assertFalse(exact_insertion(before, bad, "Sources", "- new"))
