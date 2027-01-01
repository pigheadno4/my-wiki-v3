import re
import unittest

from scripts.adyen_consistency import LOCATORS, MERGE_CHECKS, SOURCE_CHECKS, merge_consistency
from scripts.adyen_refresh import RefreshEvidence, review_draft, review_merge, render_callout
from scripts.adyen_routes import RouteError, check_replacements, digest, resolve_routes


class RouteTests(unittest.TestCase):
    target = "wiki/concepts/test.md"
    owner = "wiki/sources/adyen/source-a.md"
    baseline = ("---\nname: test\n---\n## Sources\n- [[source-a-new]]\n"
                "Mention [[source-a]]\n```md\n- [[source-a]]\n```\n"
                "## Related\n- [[source-a|Guide]] — old\nEnd\n")

    def resolve(self, text, paths=None):
        return resolve_routes(self.target, text, digest(text), paths or [self.owner])

    def edit(self, **kw):
        return dict(dict(target_path=self.target, update_kind="reciprocal_source_link",
                         anchor="## Related", proposed_markdown="- [[source-a]] — updated"), **kw)

    def test_use_nearest_heading_and_only_list_identity(self):
        route = self.resolve(self.baseline)[self.owner]
        self.assertEqual((route.heading, route.heading_line, route.row_line), ("## Related", 10, 11))
        self.assertEqual(route.packet()["row_sha256"], digest("- [[source-a|Guide]] — old"))
        route.check(self.edit())

    def test_fail_closed_on_missing_duplicate_and_ambiguous(self):
        for text in ("- [[source-a]]", "## Related\n- [[source-a-new]]",
                     "## Sources\n- [[other/source-a]]", "## Related\n- [[source-a]] [[other]]",
                     self.baseline + "- [[source-a]]", "## Related\n~~~\n- [[source-a]]\n~~~"):
            with self.subTest(text=text), self.assertRaises(RouteError):
                self.resolve(text)
        with self.assertRaises(RouteError):
            self.resolve(self.baseline, [self.owner, "other/source-a.md"])
        with self.assertRaises(RouteError):
            resolve_routes(self.target, self.baseline, digest("changed"), [self.owner])

    def test_block_bad_handoff(self):
        route = self.resolve(self.baseline)[self.owner]
        for edit in ({}, self.edit(anchor="## Sources"), self.edit(target_path="elsewhere"),
                     self.edit(update_kind="merge"), self.edit(proposed_markdown="- [[source-a-new]]"),
                     self.edit(proposed_markdown="- [[other/source-a]]"),
                     self.edit(proposed_markdown="- [[source-a]]\nmore")):
            with self.subTest(edit=edit), self.assertRaises(RouteError):
                route.check(edit)

    def test_reconstruct_navigation_and_detect_stale_inputs(self):
        doc = self.baseline.replace("\n", "\r\n")
        routes = self.resolve(doc)
        changes = {self.owner: self.edit()}
        expected = doc.replace("[[source-a|Guide]] — old", "[[source-a]] — updated")
        self.assertEqual(check_replacements(doc, routes, changes), expected)
        for text, edits in ((doc, {}), ("new\n" + doc, changes), (doc, {**changes, "other": {}})):
            with self.assertRaises(RouteError):
                check_replacements(text, routes, edits)


def inspect(raw, *, old="", a="Current guidance.", b="Earlier and current guidance.", change="Updated.", history="", current="Details", enabled=True):
    ev = RefreshEvidence("One\nTwo\nThree\n" + raw, old, consistency=enabled)
    draft = dict(overview="Guide", caption="Caption", details=current, answers=[a, b],
                 quotes=[dict(line=i+1, text=t) for i, t in enumerate(ev.lines[:3])], change=change)
    page = f"Guide\n{current}\n{render_callout(change)}\n## Historical snapshot\n{history}"
    return {(h["rule"], h["field"]) for h in review_draft(ev, draft, page, "")}


class ConsistencyTests(unittest.TestCase):
    def test_check_names_and_expressions(self):
        names = set()
        for g in SOURCE_CHECKS + LOCATORS + MERGE_CHECKS:
            self.assertNotIn(g.name, names)
            names.add(g.name)
            re.compile(g.claim)
            re.compile(g.qualifier)

    def test_history_needs_both_captures_and_local_correction(self):
        key = "grabpay_reference", "history"
        kwargs = dict(history="Optional reason/reference.", a="For GrabPay this is required.")
        self.assertNotIn(key, inspect("GrabPay", **kwargs))
        self.assertNotIn(key, inspect("GrabPay", old="Another method", **kwargs))
        self.assertIn(key, inspect("GrabPay", old="GrabPay", **kwargs))
        self.assertNotIn(key, inspect("GrabPay", old="GrabPay",
                                      change="The optional field has an exception. GrabPay requires it.", **kwargs))

    def test_qualifier_in_another_answer_does_not_transfer(self):
        key = "ip_scheme", "answer_1"
        raw = "Native 3D Secure 2\nshopperIP required for Visa and JCB transactions"
        kwargs = dict(old=raw, a="Provide shopperIP.", b="For Visa and JCB, provide shopperIP.")
        self.assertIn(key, inspect(raw, **kwargs))
        self.assertNotIn(key, inspect(raw, **kwargs, enabled=False))
        self.assertNotIn(key, inspect("shopperIP", **kwargs))
        self.assertNotIn(key, inspect(raw, a=kwargs["b"]))

    def test_binding_keeps_raw_line_numbers_and_ignores_metadata(self):
        header = "<!-- Source URL: /grabpay -->\n\n---\ntitle: GrabPay\n---\n"
        self.assertNotIn("grabpay_reference", RefreshEvidence(header, header).hints())
        hint = RefreshEvidence(header + "GrabPay", "\nGrabPay").hints()["grabpay_reference"]
        self.assertEqual((hint["current_line"], hint["previous_line"]), (6, 2))

    def test_local_locator_does_not_borrow_previous_sentence(self):
        raw = "To partially capture a payment, enable manual capture.\nRefunds."
        key = "partial_manual", "answer_1"
        claim = "Test (line 4). Partial capture requires manual capture "
        self.assertIn(key, inspect(raw, a=claim + "(line 5)."))
        self.assertIn(key, inspect(raw, a=claim + "(lines 4–500)."))
        self.assertNotIn(key, inspect(raw, a=claim + "(lines 4–5)."))

    def test_review_retained_and_changed_paragraphs_with_evidence(self):
        ev = RefreshEvidence("Android Drop-in v4")
        sentence = "Drop-in v4 prerequisite"
        evidence = {"one": ev}
        hits = review_merge(evidence, "+" + sentence, "# Page\n" + sentence, [], {"one"})
        self.assertEqual([h["field"] for h in hits if h["rule"] == "version_heading"], ["diff:1", "prior:2"])
        self.assertEqual(review_merge(evidence, "-" + sentence, sentence, [], {"one"}), [])

    def test_do_not_pool_scope_across_siblings(self):
        prose = [("diff:1", "ach disclaimermessage is a string")]
        separate = {"a": RefreshEvidence("disclaimerMessage"), "b": RefreshEvidence("ACH direct debit")}
        self.assertFalse(list(merge_consistency(separate, prose)))
        joined = {"a": RefreshEvidence("ACH direct debit\ndisclaimerMessage")}
        hits = list(merge_consistency(joined, prose))
        self.assertEqual(hits[0]["evidence"][0][0]["current_line"], 2)

    def test_return_url_citations_must_cover_each_date_and_platform(self):
        detail = "returnUrl. Include the protocol: http:// or https://."
        section = f"\n## Web API only\n{detail}\n## Flutter API only\n## Make a payment\n{detail}"
        raw = "<!-- Fetched: 2026-09-10 -->" + section
        old = "<!-- Fetched: 2026-02-12 -->" + section
        claim = "Flutter API-only HTTP or HTTPS return URL (2026-02-12 line {} and 2026-09-10 lines {})."
        key = "return_protocol", "change"
        # inspect() prepends three quote lines to the current capture.
        self.assertIn(key, inspect(raw, old=old, change=claim.format(3, "9–9")))
        self.assertIn(key, inspect(raw, old=old, change=claim.format(6, "6–6")))
        self.assertNotIn(key, inspect(raw, old=old, change=claim.format(6, "8–9")))
