"""Independent examples for NetSuite comparisons. No campaign IDs are needed."""
from hashlib import sha256
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from stripe_ingest_checks import ReviewIndex, record_hash

KEY = "netsuite_service_sale_item_id"
MATCH = f"Price matching overrides the `{KEY}` metadata key on a price."
META = f"Link recurring prices with `{KEY}`. Metadata linking takes precedence over dynamic linking."
CASH = "Dispute fees or dispute reversals: `Cash Back`"
OTHER = "The chargeback reversal appears as an **Other Deposit** line item."


def add(index, job, text, *, detail=None, provider="netsuite", lines=None):
    url = "https://docs.stripe.com/use-stripe-apps/" + provider + "/" + job
    raw = f"<!-- Source URL: {url} -->\n<!-- Fetched: 2026-01-12 -->\n\n{text}"
    size = len(raw.splitlines())
    locator = lines or f"L4–L{size}"
    order = dict(job_id=job, canonical_url=url, raw_path=job+".md",
                 raw_sha256=sha256(raw.encode()).hexdigest(), target="sources/"+job+".md",
                 target_sha256=None, concept="concepts/"+job+".md", concept_sha256="seed")
    body = dict(details=(detail or text)+" ("+locator+")", summary="Test integration", title=job)
    receipt = dict(job_id=job, raw_path=order["raw_path"], raw_sha256=order["raw_sha256"],
                   attempt=1, source_page=body["details"], status="candidate_ready")
    review = dict(job_id=job, verdict="approved", attempt=1, review_scope="full",
                  required_changes=[], shared_update_decisions=[job])

    def role(name, result):
        return dict(result=result, call=dict(job=job, session_sha256=name, answer_sha256=record_hash(result)))

    attempt = dict(input=dict(**order, attempt=1, baseline_sha256=None, complete_lines=[1, size]),
                   worker=role("worker", body), reviewer=role("review", review), receipt=receipt)
    index.add(order, attempt, raw)


class NetSuiteTests(unittest.TestCase):
    def setUp(self):
        self.index = ReviewIndex("rules")

    def test_same_field_precedence_and_retirement(self):
        add(self.index, "one", MATCH)
        add(self.index, "two", MATCH)
        self.assertFalse(self.index.candidates())
        add(self.index, "three", META)
        p, = self.index.proposals()
        self.assertTrue(p["review_required"])
        self.assertEqual(len(p["targets"]), 6)
        self.assertIn(KEY, p["draft"])
        self.assertIn("recurring", p["draft"])
        self.index.invalidate("two")
        self.assertNotEqual(p["dependency"], self.index.proposals()[0]["dependency"])
        add(self.index, "three", MATCH)
        self.assertFalse(self.index.proposals())

    def test_wrong_field_scope_product_or_unsupported_side(self):
        add(self.index, "one", MATCH)
        for text, kw in [(META.replace(KEY, "netsuite_customer_id"), {}),
                         (META.replace(KEY, KEY + "_extra"), {}),
                         (META.replace("takes", "never takes"), {}),
                         (META, dict(provider="adobe-commerce")),
                         (META, dict(detail="Read the guide.")),
                         (META, dict(detail=MATCH)),
                         (META+"\nAdditional example", dict(detail=META, lines="L5")),
                         ("```\n"+META+"\n```", dict(detail=META))]:
            with self.subTest(text=text, kw=kw):
                add(self.index, "two", text, **kw)
                self.assertFalse(self.index.candidates())

    def test_distinct_price_scopes(self):
        add(self.index, "one", "For one-time prices, "+MATCH)
        add(self.index, "two", META)
        self.assertFalse(self.index.proposals())
        add(self.index, "two", META.replace("recurring", "one-time"))
        self.assertEqual(len(self.index.proposals()), 1)

    def test_one_time_support_and_bad_locators(self):
        add(self.index, "a", MATCH + "\nFor one-time prices you cannot use metadata.",
            detail=MATCH + " For one-time prices you cannot select an item with metadata.")
        add(self.index, "b", META.replace("recurring", "one-time"))
        self.assertIn("rules out one-time", self.index.proposals()[0]["draft"])
        with self.assertRaisesRegex(ValueError, "locator"):
            add(self.index, "a", MATCH, lines="L1–L1000000000")
        self.assertFalse(self.index.candidates())

    def test_dispute_reversal_is_distinct_from_fee_refund(self):
        add(self.index, "a", CASH)
        for text in (OTHER.replace("chargeback reversal", "fee refund"),
                     "## Dispute reversals\nThe fee refund appears as an Other Deposit line item.",
                     "Dispute reversals do not appear as an Other Deposit.",
                     "Dispute reversals: Cash Back. Stripe fee refunds: Other Deposit."):
            add(self.index, "b", text, detail=text.replace("\n", " "))
            self.assertFalse(self.index.candidates())
        add(self.index, "b", OTHER, detail="The fee refund and chargeback reversal appeared as separate Other Deposit lines.")
        p, = self.index.proposals()
        self.assertIn("Cash Back", p["draft"])
        self.assertIn("Other Deposit", p["draft"])
        self.assertEqual(len(p["targets"]), 4)
        self.index.invalidate("a")
        self.assertFalse(self.index.proposals())


if __name__ == "__main__":
    unittest.main()
