"""Advisory source and correction checks with independent synthetic captures."""
import sys
import unittest
from copy import deepcopy
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from stripe_correction_prep import attach, binding, fingerprint, prepare
from stripe_refresh_review import Capture, Guide, digest, prepare_source, source_findings


def sample(route, raw, when="2026-12-29"):
    url = "https://docs.stripe.com/" + route
    body = f"<!-- Source URL: {url} -->\n" + raw
    return Capture(url, f"raw/stripe-sample-{when}.md", digest(body), body)


def submission(guide):
    d = guide.docs["current"]
    body = dict(answers=["Use MCP to buy it.", "Updated instructions."],
                summary="An experimental MCP service for one-time purchases.",
                details="Setup", caption="Title", definition="Description", change="Change")
    receipt = dict(raw_sha256=d.sha, raw_path=d.path, quotes=[], suggestions=dict(concepts=[]))
    return body, receipt


class SourceChecks(unittest.TestCase):
    def test_answer_cannot_borrow_qualifier_from_chapter(self):
        guide = Guide(sample("agentic-commerce/monetize-mcp", "Experimental MCP\nSupports one-time purchases."))
        cues = prepare_source(guide)
        body, receipt = submission(guide)
        flags = source_findings(guide, body, receipt, cues)
        self.assertEqual([(row["rule"], row["field"]) for row in flags], [("purchase_scope", "task")])
        self.assertEqual(flags[0]["evidence"]["current"]["lines"], [2, 3])
        body["answers"][0] = "The experimental service handles a single purchase."
        self.assertEqual(source_findings(guide, body, receipt, cues), [])

    def test_changed_and_retained_conditions_on_unknown_route(self):
        now = sample("new", "A permit is required.\nNew users must opt in.")
        old = sample("new", "A permit is required.\nOnly members can opt in.", "2026-10-03")
        out = prepare_source(Guide(now, old))
        self.assertEqual(out["previous_lines"], [3, 2])
        self.assertEqual(out["conditional_lines"], [3, 2])
        self.assertIn("unflagged", out["instruction"])
        self.assertEqual(out["cues"], {})

    def test_no_guess_at_missing_previous_side(self):
        guide = Guide(sample("activity-logs", "authentication_method_added\n"
                            "authentication_method_removed\nauthentication_method_reset"))
        cues = prepare_source(guide)
        self.assertEqual(cues["unresolved"][0]["rule"], "method_events")
        self.assertFalse(cues["cues"])

    def test_missing_or_unrelated_link(self):
        doc = sample("invoicing/automatic-collection", "next_payment_attempt on invoice.payment_failed")
        self.assertTrue(prepare_source(Guide(doc))["unresolved"])
        with self.assertRaises(ValueError):
            Guide(doc, linked=sample("other", "invoice.updated next_payment_attempt"))
        linked = sample("billing/revenue-recovery/smart-retries", "invoice.updated next_payment_attempt")
        self.assertIn("linked", prepare_source(Guide(doc, linked=linked))["cues"]["automation_event"]["evidence"])

    def test_exact_capture_identity_order_and_query(self):
        doc = sample("new?via=api", "Setup")
        with self.assertRaises(ValueError):
            Guide(doc, sample("new?via=ui", "Setup", "2026-08-01"))
        with self.assertRaises(ValueError):
            Guide(doc, doc)
        with self.assertRaises(ValueError):
            Capture(doc.url, doc.path, doc.sha, doc.text+"!")

    def test_tampered_cues_wrong_receipt_or_blank(self):
        guide = Guide(sample("new", "Text"))
        for edit in ("cues", "path", "blank", "quotes"):
            cues = prepare_source(guide)
            body, receipt = submission(guide)
            if edit == "cues":
                cues["pins"]["current"][1] += "!"
            if edit == "path":
                receipt["raw_path"] += "!"
            if edit == "blank":
                body["answers"][1] = "  "
            if edit == "quotes":
                receipt["suggestions"]["concepts"].append({"quote_indexes": [-1]})
            with self.assertRaises(ValueError):
                source_findings(guide, body, receipt, cues)


class PreparationChecks(unittest.TestCase):
    def setUp(self):
        route = "billing/scripts/discount-calculation"
        self.docs = {"item": Guide(sample(route, "Extension-backed offer recalculates on acceptance."))}
        self.pages = {"facts": "# A\nCoupons recalculate after acceptance.\n\n# B\nRecalculate the coupon.\n"}
        self.chapters = {"details": "Explanation"}
        a = digest("test")
        self.pins = dict(packet=a, rules=a, audits=a, routes=a, baselines={"facts": a}, contributors={"item": a})
        self.bundle = prepare(self.docs, self.pages, self.chapters, self.pins)
        self.report = dict(verdict="changes_requested", required_changes=["Which coupon recalculates?"])

    def bind(self):
        return binding(self.docs, self.pages, self.chapters, self.pins)

    def test_suggest_every_occurrence_no_approval(self):
        result = attach(self.bundle, self.bind(), self.report, fingerprint(self.report))
        self.assertEqual(result["tasks"][0]["possible_locations"], [0, 1])
        self.assertEqual([v["line"] for v in self.bundle["data"]["findings"]], [2, 5])
        self.assertEqual(len(self.bundle["data"]["evidence"]), 1)
        self.assertFalse(result["verified"])
        self.assertTrue(result["tasks"][0]["needs_review"])

    def test_unknown_request_remains_open(self):
        self.report["required_changes"] = ["Verify currency limits"]
        entry, = attach(self.bundle, self.bind(), self.report, fingerprint(self.report))["tasks"]
        self.assertTrue(entry["needs_review"])
        self.assertFalse(entry["possible_locations"])

    def test_changed_input_disallows_reuse(self):
        for target in ("packet", "rules", "routes", "audits", "baselines", "contributors", "chapter", "page"):
            pins = deepcopy(self.pins)
            pages, chapters = self.pages.copy(), self.chapters.copy()
            if target == "page":
                pages["facts"] += "edit"
            elif target == "chapter":
                chapters["details"] += "edit"
            elif isinstance(pins[target], dict):
                pins[target][next(iter(pins[target]))] = digest("edit")
            else:
                pins[target] = digest("edit")
            with self.assertRaisesRegex(ValueError, "stale"):
                fresh = binding(self.docs, pages, chapters, pins)
                attach(self.bundle, fresh, self.report, fingerprint(self.report))

    def test_tampered_preparation_or_wrong_report(self):
        with self.assertRaises(ValueError):
            attach(self.bundle, self.bind(), self.report, digest("old report"))
        self.bundle["data"]["findings"].clear()
        with self.assertRaises(ValueError):
            attach(self.bundle, self.bind(), self.report, fingerprint(self.report))

    def test_ambiguous_source_never_supplies_witness(self):
        self.docs["item2"] = self.docs["item"]
        self.pins["contributors"]["item2"] = digest("new")
        self.chapters["more"] = "Another chapter"
        data = prepare(self.docs, self.pages, self.chapters, self.pins)["data"]
        self.assertTrue(data["unresolved"])
        self.assertFalse(data["findings"])
        self.pins["contributors"] = dict(reversed(list(self.pins["contributors"].items())))
        with self.assertRaisesRegex(ValueError, "reordered"):
            self.bind()


if __name__ == "__main__":
    unittest.main()
