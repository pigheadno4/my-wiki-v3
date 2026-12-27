"""Classification checks use the current capture and the individual claim only."""
from hashlib import sha256
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from stripe_ingest_checks import check_claims

RAW = """<!-- Source URL: https://example.org/guide -->
## Webhooks
### Snapshot events
#### Ruby
~~~ruby
context = event.context
api_key = account_api_keys[context]
~~~
### Thin event handler (Clover+)
Use context for the organization. You must set the Stripe-Context header manually for API calls except .fetchRelatedObject() and .fetchEvent(), which supply it automatically.
"""
SCOPE = "For Clover+ organization thin event handlers, "
RULE = "set Stripe-Context manually except for .fetchEvent() and .fetchRelatedObject()."


def screen(q1, q2="", raw=RAW):
    order = dict(job_id="other-guide", canonical_url="https://example.org/guide",
                 raw_sha256=sha256(raw.encode()).hexdigest())
    return check_claims(order, raw, dict(q1=q1, q2=q2))["findings"]


class WebhookScope(unittest.TestCase):
    def test_evidence_is_local_to_the_capture_and_claim(self):
        bad = "Clover+ organization handlers must pass Stripe-Context except for the two automatic fetch methods."
        lead, = screen("Read the thin event handler guide. " + bad, SCOPE + RULE)
        self.assertEqual((lead["kind"], lead["field"], lead["claim"]), ("webhook_context", "q1", bad))
        self.assertEqual(lead["lines"], [3, 6, 7, 9, 10])
        self.assertEqual(lead["evidence"], [RAW.splitlines()[i-1] for i in lead["lines"]])
        self.assertIn("thin", lead["question"])
        self.assertEqual(screen(SCOPE + RULE), [])

    def test_other_answer_or_clause_cannot_supply_scope(self):
        for phrase in ("Clover+ organization snapshot handlers must pass Stripe-Context.",
                       "Thin events have a different payload; organization handlers must set Stripe-Context.",
                       "Clover+ thin and snapshot organization handlers must set Stripe-Context.",
                       "For Clover+ organization handlers, " + RULE,
                       "For organization thin handlers, " + RULE,
                       "For Clover+ thin event handlers, " + RULE,
                       "For Clover+ thin events, review the payload. Stripe-Context is required."):
            with self.subTest(phrase=phrase):
                lead, = screen(SCOPE + RULE, phrase)
                self.assertEqual(lead["field"], "q2")

    def test_automatic_methods_are_exceptions(self):
        for phrase in ("pass Stripe-Context on all API calls.",
                       "set Stripe-Context except for fetchEvent().",
                       "pass Stripe-Context on fetchRelatedObject() and fetchEvent()."):
            with self.subTest(phrase=phrase):
                self.assertTrue(screen(SCOPE + phrase))
        self.assertFalse(screen("Organization snapshots used event.context for API key selection. " +
                                SCOPE + RULE))
        self.assertFalse(screen(SCOPE + "set the Stripe-Context header manually on other API calls, "
                                "but fetch_event and fetch_related_object do this automatically."))

    def test_a_contrast_is_different_from_a_shared_instruction(self):
        note = ("Compare the snapshot example's account key lookup and the manual Stripe-Context "
                "requirement with two automatic exceptions for Clover+ organization thin handlers.")
        self.assertFalse(screen("", note))
        self.assertFalse(screen("The snapshot example selects the API key, whereas " + SCOPE + RULE))
        self.assertFalse(screen(SCOPE + "pass Stripe-Context except on the two automatic fetch methods."))
        self.assertTrue(screen("", note.replace("thin handlers", "handlers")))
        self.assertTrue(screen("", note.replace("two automatic exceptions", "no exceptions")))
        self.assertTrue(screen("Both snapshot and Clover+ organization thin handlers must " + RULE))

    def test_conditional_evidence_in_fences_or_another_section_cannot_qualify(self):
        for raw in (RAW.replace("Use context", "~~~md\nUse context") + "~~~\n",
                    RAW.replace("except .fetchRelatedObject()", "except .unrelated()")):
            self.assertFalse(screen("Always set Stripe-Context.", raw=raw))

    def test_no_assumption_from_other_material(self):
        for claim in ("See the Stripe-Context header guide.",
                      "The snapshot example selects the account key from event.context.",
                      "The examples do not require all handlers to set Stripe-Context.",
                      "The SDK uses stripeContext for its workload identity."):
            with self.subTest(claim=claim):
                self.assertFalse(screen(claim))
        for evidence in (RAW.replace("Clover+", "legacy"), RAW.replace("organization", "customer"),
                         RAW.replace("Thin event handler", "Request header"),
                         RAW.replace("### Thin", "~~~md\n### Thin") + "~~~\n",
                         RAW.replace("Use context", "## SDK\nUse context"),
                         RAW.replace("Stripe-Context", "An-Example-Header")):
            with self.subTest(evidence=evidence):
                self.assertFalse(screen("Always set Stripe-Context.", raw=evidence))

    def test_quoted_claims_and_source_receipts_are_outside_triage(self):
        order = dict(job_id="other", canonical_url="https://example.org/guide",
                     raw_sha256=sha256(RAW.encode()).hexdigest())
        bad = "Organization handlers must set Stripe-Context."
        for result in (dict(q1="", q2="", quotes=[bad]), dict(summary=bad, details=bad)):
            self.assertFalse(check_claims(order, RAW, result)["findings"])


if __name__ == "__main__":
    unittest.main()
