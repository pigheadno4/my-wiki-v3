"""Independent examples and changed-input checks for the Stripe evidence helpers."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from stripe_ingest_checks import ReviewIndex, check_claims, _pairs


def inspect(raw, claim):
    raw = "<!-- Source URL: https://example.org -->\n" + raw
    order = dict(job_id="example", canonical_url="https://example.org", raw_sha256=sha256(raw.encode()).hexdigest())
    result = check_claims(order, raw, dict(q1=claim, q2="Navigation."))
    return [e["kind"] for e in result["findings"]]


class FirstPass(unittest.TestCase):
    def test_scope_is_not_actor(self):
        evidence = "For partner accounts, before settlement, check the `tax_amount`."
        self.assertEqual(inspect(evidence, "Partner accounts must check `tax_amount` before settlement."), ["actor"])
        self.assertEqual(inspect(evidence, "Check `tax_amount` for partner accounts before settlement."), [])
        self.assertEqual(inspect(evidence, "Check `tax_amount`."), ["sequence"])

    def test_condition_is_attached_to_completion(self):
        raw = ('Setup is complete when you get a `ready.event` confirming the following fields:\n'
               '```\n"base": "active",\n"extras": "active" // Only visible if requested\n```')
        self.assertEqual(inspect(raw, "Completion requires ready.event with active base. "
                                 "The example also shows extras if requested."), ["completion"])
        self.assertEqual(inspect(raw, "Completion requires ready.event with active base "
                                 "and all requested capabilities."), [])
        self.assertEqual(inspect(raw, "The example shows extras."), [])

    def test_currency_and_version_scope(self):
        evidence = "#### Source currency - CAD [Public preview]"
        self.assertEqual(inspect(evidence, "Public-preview GBP and CAD routes are shown."), ["preview"])
        self.assertEqual(inspect(evidence, "GBP and public-preview CAD routes are shown."), [])
        self.assertEqual(inspect(evidence, "Private-preview CAD routes are shown."), ["preview"])
        legacy = "The v3 version of Example is a legacy integration."
        self.assertEqual(inspect(legacy, "Build a new v3 integration for Example."), ["version"])
        self.assertEqual(inspect(legacy, "Avoid building a new v3 integration for Example."), [])

    def test_bad_identity(self):
        with self.assertRaisesRegex(ValueError, "drift"):
            check_claims(dict(job_id="x", raw_sha256="x", canonical_url="a"), "bad", {})


class Comparisons(unittest.TestCase):
    def test_methods_and_units(self):
        details = "Manual payouts by speed"
        for eta in ("in two hours", "within 120 minutes"):
            candidate, = _pairs("Standard manual payouts arrive " + eta +
                                ".\nInstant manual payouts arrive within 20 minutes.", details)
            self.assertEqual(candidate[2], "120 minutes")
            self.assertEqual(candidate[4]["instant"], ["within 20 minutes"])
        self.assertFalse(list(_pairs("Instant manual payouts arrive in one hour.", details)))
        self.assertFalse(list(_pairs("| Standard manual payout | in one hour |", details)))
        self.assertFalse(list(_pairs("Standard manual payouts arrive in one hour.", "Unrelated")))
        qualified, = _pairs("Standard manual payouts generally arrive within two hours.", details)
        self.assertEqual(qualified[4]["standard"], "generally within two hours")

    def test_object_boundaries_and_literal_examples(self):
        details = "ACH payroll on bank_channel and transfer_code"
        intent = "## Create a PayoutIntent\n- `bank_channel`: Set to `payroll`"
        self.assertFalse(list(_pairs(intent, details)))
        raw = intent + '\n## Outbound Payments\nSet `"transfer_code": "payroll"` for payroll.'
        candidate, = _pairs(raw, details)
        self.assertEqual(candidate[2], "transfer_code")
        self.assertEqual(candidate[4]["payout_intent"], ["bank_channel"])
        self.assertFalse(list(_pairs(raw, "ACH payroll on bank_channel")))
        self.assertFalse(list(_pairs("```\n" + raw + "\n```", details)))

    def test_independence_and_removal(self):
        root = ROOT / "tracking/ingest/stripe/stripe-campaign-47/source-generation"
        rows = json.loads((root / "manifest.json").read_bytes())["jobs"]
        index = ReviewIndex("version")
        for suffix in ("legacy-v1-moving-money-payouts", "money-movement-timelines"):
            job = "treasury-connect-" + suffix
            order, = [j for j in rows if j["job_id"] == job]
            saved = json.loads((root / "attempts" / (job + ".json")).read_bytes())
            attempt = saved["attempts"][str(saved["accepted"])]
            raw = (ROOT / order["raw_path"]).read_text()
            index.add(order, attempt, raw)
        proposal, = index.proposals()
        self.assertTrue(proposal["review_required"])
        self.assertEqual(len(proposal["targets"]), 3)
        self.assertIn(order["concept"], proposal["targets"])
        for change in ("raw", "review", "baseline"):
            modified = deepcopy(attempt)
            if change == "review":
                modified["reviewer"]["call"]["session_sha256"] = attempt["worker"]["call"]["session_sha256"]
            if change == "baseline":
                modified["input"]["baseline_sha256"] = "unexpected"
            with self.assertRaises(ValueError):
                index.add(order, modified, raw + ("!" if change == "raw" else ""))
            self.assertFalse(index.proposals())
            index.add(order, attempt, raw)
            self.assertEqual(index.proposals(), [proposal])


if __name__ == "__main__":
    unittest.main()
