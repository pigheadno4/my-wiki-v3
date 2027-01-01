---
title: "Stripe — Visa Compelling Evidence 3.0 Disputes"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/disputes/api/visa-ce3"
raw_files:
  - "stripe-disputes-api-visa-ce3-2026-12-29.md"
  - "stripe-disputes-api-visa-ce3-2026-11-07.md"
  - "stripe-disputes-visa-ce3-2026.md"
tags: [stripe, disputes, visa, ce-3, compelling-evidence, friendly-fraud, api]
---

## December 29, 2026 · Visa Compelling Evidence 3.0 disputes

The December 29, 2026 Stripe guide measures the Visa CE 3.0 historical transaction window from dispute creation (`dispute.created`). Each qualifying prior transaction must fall 120–365 days before that date, inclusive.

- For Visa network reason code `10.4`, use at least two paid, undisputed transactions that Stripe processed using the disputed transaction’s payment method. Validation charges are excluded.
- Provide product descriptions for all three transactions and set `merchandise_or_services` on the disputed transaction to `merchandise` or `services`.
- All three transactions must share two main evidence elements or one main and one secondary element. Main elements are purchase IP and either device fingerprint or device ID. The two device identifiers cannot form a valid pair. Secondary elements are shipping address, customer email and customer account ID.
- In sandboxes, Stripe permits any two test transactions without checking their payment method or date. Evidence matching rules still apply.

The May 9, 2026 guide (lines 15–17) and November 7, 2026 guide (lines 16–18) specified 120–364 days before the disputed transaction. The December 29, 2026 guide (lines 16–18) retains the 120-day minimum, raises the maximum to 365 days and measures both bounds from dispute creation. The captures establish a documentation change without specifying an effective date or API version.

Evidence — [[raw/stripe-disputes-api-visa-ce3-2026-12-29|Visa Compelling Evidence 3.0 disputes, December 29]] · December 29, 2026, Visa CE 3.0 qualifying disputes, lines 15–31, Autofilled evidence, lines 109–111, and Testing, lines 138–142.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

API-level details for submitting Visa Compelling Evidence 3.0 (CE 3.0) to fight friendly fraud disputes. Covers qualifying criteria, the enhanced evidence object structure, status lifecycle, and test setup. Qualifying evidence can increase the chance of issuer reversal; CE eligibility and submission do not establish the overall dispute outcome. See [[stripe]] and [[disputes]].

## Qualifying Criteria

All of the following must be true:

1. Visa transaction with **network reason code 10.4**
2. **2 prior undisputed transactions** using the same payment method, **120–364 days** before the disputed transaction; must be paid, not validation charges
3. **Product descriptions** provided for all 3 transactions (disputed + 2 prior)
4. `merchandise_or_services` set to `merchandise` or `services`
5. All 3 transactions share **2 main** OR **1 main + 1 secondary** evidence elements:

| Main elements | Secondary elements |
| --- | --- |
| Customer purchase IP | Shipping address |
| Customer device fingerprint OR customer device ID | Customer email address |
| | Customer Account ID |

> Device fingerprint + device ID together is NOT a valid combination.

## API Object Structure

Evidence goes in `evidence.enhanced_evidence.visa_compelling_evidence_3`:

```json
{
  "enhanced_evidence": {
    "visa_compelling_evidence_3": {
      "disputed_transaction": {
        "customer_email_address": "...",
        "customer_purchase_ip": "...",
        "merchandise_or_services": "merchandise",
        "product_description": "..."
      },
      "prior_undisputed_transactions": [
        { "charge": "ch_...", "customer_email_address": "...", "customer_purchase_ip": "...", "product_description": "..." },
        { "charge": "ch_...", "customer_email_address": "...", "customer_purchase_ip": "...", "product_description": "..." }
      ]
    }
  }
}
```

Eligibility tracked in `evidence_details.enhanced_eligibility.visa_compelling_evidence_3`.

- [[raw/stripe-changelog-acacia-2024-10-28-visa-compelling-evidence-3-0-2026-11-07]] — 2024-10-28.acacia reference. Visa Compelling Evidence 3.0 Dispute evidence and eligibility field additions.

## CE 3.0 Status Values

| Status | Meaning |
| --- | --- |
| `requires_action` | Check `required_actions[]` array for what's missing |
| `qualified` | Ready to submit CE 3.0 evidence |
| `not_qualified` | Evidence ineligible; standard submission used instead |

CE 3.0 status is separate from `dispute.status` (won/lost).

## Submission Notes

- Use `submit: false` to save evidence without submitting
- Stripe advises also filling the standard `evidence` object as fallback if Visa disapproves the CE 3.0 submission; this is advice for the standard path, not an additional CE eligibility criterion
- When Stripe identifies a dispute as CE 3.0 eligible, it **attempts** to autofill the disputed transaction and prior-transaction evidence; manual CE 3.0 evidence can still be added. Complete automatic evidence is not guaranteed. Stripe must have processed all prior undisputed transactions
- Check `enhanced_eligibility_types` array on dispute object for eligibility

## Testing

| Method | Value |
| --- | --- |
| Card number | `4000000404000038` |
| PaymentMethod | `pm_card_createCe3EligibleDispute` |
| Token | `tok_createCe3EligibleDispute` |

In the captured test environment, any two test transactions can be used as `prior_undisputed_transactions` without validating their payment method or transaction date; primary and secondary evidence elements are still validated. This exception does not relax live CE 3.0 criteria. Simulate overall dispute win/loss with `uncategorized_text: "winning_evidence"` or `"losing_evidence"`; CE qualification status is separate.

## Related Pages

- [[disputes]] — concept page (updated with CE 3.0 API details)
- [[source-stripe-disputes-api]] — general disputes API (retrieve/update/list)
- [[source-stripe-disputes-best-practices]] — CE 3.0 Dashboard workflow
- [[stripe-3d-secure]] — liability shift for fraudulent disputes

## Raw Sources

- [[raw/stripe-disputes-api-visa-ce3-2026-12-29|December 29, 2026 · Visa Compelling Evidence 3.0 disputes]]

- [[raw/stripe-disputes-api-visa-ce3-2026-11-07|Previous capture for comparison]]

- [[raw/stripe-disputes-visa-ce3-2026|May 9, 2026 Visa CE 3.0 API guide]] — factual capture for eligibility, attempted autofill, submission, and test conditions.

## Related raw API references

- [[raw/stripe-disputes-api-visa-ce3-2026-11-07|November 7, 2026 same-URL CE 3.0 capture]] — presentation and sandbox-terminology variant; no new production eligibility or autofill guarantee.
