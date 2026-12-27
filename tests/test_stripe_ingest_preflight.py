"""Check routing and formatting before a draft can hold up the round."""
import unittest

from scripts import validate_wiki as wiki
from scripts import stripe_ingest_routing as routing


class EarlyRouting(unittest.TestCase):
    def test_mobile_overview_missing_from_slug_ranking(self):
        url = "https://docs.stripe.com/sdks/android"
        raw = "Android PaymentSheet, FlowController and Mobile Payment Element"
        overview = "Android\n## Three UI Options\nPayment Sheet, Flow Controller, Payment Element"
        owners = {"https://docs.stripe.com/payments/mobile": [("native", overview)],
                  "https://docs.stripe.com/sdks/mobile-sdk-versioning": [("policy", "Android")]}
        self.assertEqual(routing.navigation_parents(url, raw, owners), ["native"])

    def test_no_coverage_from_url_or_unrelated_platform(self):
        owners = {"https://docs.stripe.com/payments/mobile": [
            ("wrong", "iOS\nPayment Sheet Flow Controller Payment Element"),
            ("adjacent", "Android SDK release process")]}
        for url in ("https://docs.stripe.com/sdks/android", "https://example.org/sdks/android"):
            self.assertEqual(routing.navigation_parents(
                url, "Android PaymentSheet, FlowController, Payment Element", owners), [])

    def test_variants_keep_distinct_nearest_parent_candidates(self):
        owners = {"https://docs.stripe.com/stripe-apps/components": [
            ("prior", "library"), ("proposed", "library")],
            "https://docs.stripe.com/stripe-apps": [("broad", "Apps")]}
        url = "https://docs.stripe.com/stripe-apps/components/box?app-sdk-version=8"
        self.assertEqual(routing.navigation_parents(url, "Box", owners), ["prior", "proposed"])

    def test_do_not_suggest_self_or_unrelated_provider(self):
        owners = {"https://docs.stripe.com/stripe-apps": [("self", "Apps")]}
        for url in ("https://example.org/stripe-apps/box", "https://docs.stripe.com/stripe-apps"):
            self.assertEqual(routing.navigation_parents(url, "Apps", owners), [])


class EarlyFormatting(unittest.TestCase):
    text = "---\ntitle: Example\ntype: concept\ncategory: technology\ntags: [stripe]\n---\n## Sources\n"

    def check(self, text):
        errors = []
        wiki.check_text(wiki.WIKI / "concepts/example.md", text, {"planned"}, errors)
        return errors

    def test_marker_in_fact_and_warning(self):
        issues = self.check(self.text + "Version \x60TBD\x60\n> [!warning] Contradiction\n> TBD\n")
        self.assertEqual(len(issues), 2)
        self.assertIn(":8:", issues[0])
        self.assertIn(":10:", issues[1])

    def test_missing_link_and_field(self):
        issues = self.check(self.text.replace("title: Example\n", "") + "[[planned]] [[unknown]]")
        self.assertEqual(len(issues), 2)
        self.assertIn("title", issues[0])
        self.assertIn("unknown", issues[1])

    def test_reviewed_wording_and_planned_link(self):
        self.assertEqual(self.check(self.text + "Undetermined. [[planned#Section|Read]]\n"), [])
