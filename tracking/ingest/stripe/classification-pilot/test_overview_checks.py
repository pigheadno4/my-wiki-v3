import unittest

from overview_checks import overview_candidate, route_choices, verify_coverage, verify_formal_actor


class OverviewChecks(unittest.TestCase):
    def test_route_hint_is_not_limited_to_pages_named_overview(self):
        for path in ("refunds", "disputes/", "tool/overview?locale=en", "financial-connections"):
            self.assertTrue(overview_candidate("https://docs.stripe.com/" + path))
        for path in ("", "api/charges/create", "products/setup", "disputes/responding"):
            self.assertFalse(overview_candidate("https://docs.stripe.com/" + path))

    def test_link_in_excerpt_does_not_become_a_concept_option(self):
        choices = route_choices({"concepts": {"stripe-monitoring": "See [[other]]"},
                                 "sources": {"source-stripe-cases": "See [[missing]]"}})
        self.assertIn("stripe-monitoring", choices)
        self.assertIn("source-stripe-cases", choices)
        self.assertNotIn("other", choices)
        self.assertNotIn("missing", choices)

    def test_coverage_requires_the_selected_full_source_and_exact_text(self):
        text = "A request starts the process. The bank files the case."
        result = {"needs_summary": False, "target": "case", "coverage": ["The bank files the case."]}
        verify_coverage(result, "case", text)
        for key, change in (("target", "other"), ("coverage", []), ("coverage", [" "]),
                            ("coverage", ["The customer files"]), ("coverage", "The bank")):
            with self.subTest(change=change), self.assertRaises(ValueError):
                verify_coverage({**result, key: change}, "case", text)
        with self.assertRaises(ValueError):
            verify_coverage(result, "case", "")
        verify_coverage({"needs_summary": True}, "case", text)

    def test_responsibility_trigger_depends_on_question_not_topic_id(self):
        for q in ("Who formally initiates the transfer?", "Which institution files the chargeback?",
                  "Who starts a formal card dispute and what happens to my balance?",
                  "Who is responsible for filing the reversal?"):
            self.assertTrue(verify_formal_actor(q), q)
        for q in ("Who sets dispute fees?", "Which types of evidence may I submit?",
                  "Who files the form?", "When does the transfer start?"):
            self.assertFalse(verify_formal_actor(q), q)


if __name__ == "__main__":
    unittest.main()
