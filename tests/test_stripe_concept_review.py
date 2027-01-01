"""Regression checks for the early concept comparison."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from stripe_concept_review import concept_check


class ConceptReviewTests(unittest.TestCase):
    def test_unlinked_limit_and_prior_capture(self):
        topic = "## Refunds\n| EPS | Refunds within 180 days |\nUnrelated widgets"
        p = concept_check(topic, "## Limits\nEPS refunds within 180 days",
                          "## Limits\nEPS refunds within 365 days", "EPS refunds")
        row, = p["matches"]
        self.assertEqual((2, "## Refunds"), (row["line"], row["heading"]))
        self.assertEqual("EPS refunds within 180 days", row["previous"]["text"])
        self.assertTrue(row["current"]["changed"])
        self.assertEqual(2, row["current"]["line"])

    def test_unchanged_conditions_and_dated_warnings(self):
        body = "## Submit\nOmit submit_type if ui_mode is elements."
        topic = "## Older note\n> November said submit_type was always supported."
        p = concept_check(topic, body, body, "Checkout", aliases=["submit_type"])
        self.assertFalse(p["matches"][0]["current"]["changed"])
        self.assertEqual(2, p["matches"][0]["line"])
        self.assertNotIn("verdict", p)

    def test_deletion_does_not_invent_a_replacement(self):
        p = concept_check("Limit 500 widgets", "Limit 500 widgets", "Account", "Widgets")
        self.assertIsNone(p["matches"][0]["current"])
        self.assertIsNotNone(p["matches"][0]["previous"])

    def test_pin_changes_even_if_shortlist_does_not(self):
        p = concept_check("Enable alerts", "Enable alerts", "Enable alerts", "Alerts")
        q = concept_check("Enable alerts", "Enable alerts", "Enable alerts\n", "Alerts")
        self.assertEqual(p["matches"], q["matches"])
        self.assertNotEqual(p["hashes"], q["hashes"])

    def test_bound_and_empty_input(self):
        self.assertEqual([], concept_check("Apple", "Lemon", "Lemon", "Fruit")["matches"])
        p = concept_check("Pay invoice\nInvoice paid", "Pay invoice", "Pay invoice", "Invoice", limit=1)
        self.assertEqual(1, len(p["matches"]))
        with self.assertRaises(ValueError):
            concept_check("Topic", "", "current", "Name")

