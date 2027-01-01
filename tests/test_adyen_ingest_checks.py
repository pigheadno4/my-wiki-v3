import unittest

from scripts.adyen_ingest_checks import Evidence, check_draft, check_merge, quote_errors


def findings(raw, *, overview="", details="", caption="", change="", answers=("One", "Two")):
    draft = dict(overview=overview, details=details, caption=caption, change=change, answers=answers)
    return {(hit.field, hit.rule) for hit in check_draft(Evidence(raw), draft)}


class FirstPassTests(unittest.TestCase):
    condition = "When you use manual capture, capture the test payment within five days."
    bank = ("paymentMethod.sepa.ibanNumber\npaymentMethod.sepa.ownerName\n"
            "A billing address is required if the country of the IBAN is listed.\n"
            "The next payment uses storedPaymentMethodId.")
    deadline = "The provider cancels the payment and refunds the first installment."

    def test_compare_both_dates_and_preserve_locator(self):
        ev = Evidence("# Updated\n" + self.condition, "\n\n" + self.condition)
        self.assertEqual((ev.current["manual"], ev.previous["manual"]), (2, 3))
        self.assertFalse(Evidence("Other guidance", self.condition).current)

    def test_quotes_reject_duplicate_text_not_just_duplicate_line(self):
        ev = Evidence("Alpha\nBeta\nAlpha\nGamma")
        q = [dict(line=k, text=v) for k, v in enumerate(ev.lines, 1)]
        self.assertEqual(quote_errors(ev, q), ["duplicate_quote"])
        self.assertEqual(quote_errors(ev, [q[0], q[1], q[3]]), [])
        self.assertIn("quote_locator", quote_errors(ev, [dict(line=0, text="Gamma"), *q[:2]]))

    def test_caption_cannot_borrow_conditions_from_another_field(self):
        bad = "The test environment requires manual capture within five days."
        good = "Merchants using manual capture must capture test payments within five days."
        self.assertEqual(findings(self.condition, caption=bad, details=good,
                                  change=bad + " " + good, answers=(bad, good)),
                         {("caption", "capture_condition"), ("change", "capture_condition"),
                          ("answer_1", "capture_condition")})
        self.assertFalse(findings(self.condition, caption=good))
        self.assertIn(("caption", "capture_condition"),
                      findings(self.condition, caption="You must manually capture test payments."))
        self.assertFalse(findings("Unrelated.", caption=bad))

    def test_expiry_and_refund_object(self):
        self.assertIn(("current", "missed_deadline"), findings(self.deadline, change=self.deadline))
        self.assertIn(("current", "refund_object"), findings(
            self.deadline, details="The provider charges the first installment and cancels and refunds it."))
        self.assertIn(("details", "refund_intent"), findings(
            self.deadline, details=self.deadline + " Cancel uncaptured payments or refund captured ones."))
        self.assertFalse(findings(self.deadline, details=self.deadline))

    def test_account_branch_and_country(self):
        bad = "For /payments supply an IBAN. A billing address is required for listed countries."
        good = ("For initial /payments using bank details supply an IBAN. "
                "A billing address is required for IBANs from the listed countries.")
        self.assertEqual(findings(self.bank, details=bad),
                         {("details", "bank_vs_token"), ("details", "iban_country")})
        self.assertFalse(findings(self.bank, details=good))
        self.assertFalse(findings("paymentMethod.sepa.ibanNumber", details=bad))

    def test_example_extent_counts_distinct_covered_sdk_examples(self):
        raw = self.bank + "\n#### Java\na\nb\n#### PHP\nc\nd\n"
        self.assertIn(("details", "example_coverage"),
                      findings(raw, details="Several SDK examples omit the fields (lines 6–6, 7–7)."))
        self.assertFalse(findings(raw, details="Several SDK examples omit the fields (lines 6–6, 9–9)."))

    def test_action_and_exclusions(self):
        raw = "No MOTO payments.\nTake measures to reduce your fraud rate."
        self.assertEqual(findings(raw, details="Merchants must reduce fraud.",
                                  caption="Non-exempt payments need SCA."),
                         {("details", "action_vs_outcome"), ("caption", "framework_scope")})
        self.assertFalse(findings(raw, details=raw, caption="Non-exempt covered payments need SCA."))

    def test_response_below_last_sdk_does_not_count_as_an_example(self):
        raw = (self.bank + "\n#### Java\n```java\na\n```\n#### PHP\n```php\nb\n```\n"
               "**Example response**\n```json\n{}\n```\n")
        self.assertIn(("details", "example_coverage"),
                      findings(raw, details="Several SDK examples omit both fields (lines 5–8, 13–16)."))
        self.assertFalse(findings(raw, details="Several SDK examples omit both fields (lines 5–12)."))

    def test_first_and_identifier(self):
        raw = ("First payment where shopperInteraction is ecommerce.\n"
               "shopperReference is a unique reference identifying the shopper.")
        self.assertEqual(findings(raw, details="First ecommerce payment needs a unique reference."),
                         {("details", "first_payment"), ("details", "reference_owner")})
        self.assertFalse(findings(raw, details="First payment with shopperInteraction set to ecommerce "
                                  "uses the unique shopperReference."))

    def test_simulator_does_not_cover_live_setup(self):
        raw = "Before you can accept live Alipay+ payments submit a request for Alipay."
        self.assertIn(("current", "live_request"), findings(raw, details="Test setup.", change=raw))
        self.assertFalse(findings(raw, details=raw))
        self.assertIn(("current", "live_request"), findings(raw, details="Request Alipay+ for live payments."))

    def test_changed_claims_only_with_distinct_trigger(self):
        ev = Evidence("If the user selected the Cancel key, TextInput is empty.\nTimeout.")
        bad = "All canceled responses have an empty TextInput."
        good = "If the user selects Cancel, TextInput is empty."
        self.assertFalse(check_merge({"guide": ev}, f"-{bad}\n+{good}\n"))
        result = check_merge({"guide": ev}, f"-{good}\n+{bad}\n")
        self.assertEqual([(h["field"], h["rule"]) for h in result], [("diff:2", "cancel_trigger")])

    def test_do_not_apply_manual_condition_to_different_variant(self):
        bad = "+The test flow requires manual capture."
        result = check_merge({"other": Evidence("No such condition."), "actual": Evidence(self.condition)}, bad)
        self.assertEqual([r["contributor"] for r in result], ["actual"])

    def test_linked_claim_is_checked_only_against_its_own_sources(self):
        ev = Evidence(self.condition)
        bad = "+[[source-first|Guide]] Test payments require manual capture."
        self.assertEqual(check_merge({"source-other": ev}, bad), [])
        result = check_merge({"source-first": ev, "source-other": ev}, bad)
        self.assertEqual([r["contributor"] for r in result], ["source-first"])
