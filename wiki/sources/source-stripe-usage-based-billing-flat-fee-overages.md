---
title: "Stripe: Set Up a Flat Fee and Overages Pricing Model"
type: source
date_ingested: 2026-11-08
date_updated: 2026-12-29
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based-v1/use-cases/flat-fee-and-overages"
original_format: webpage
raw_files:
  - "stripe-billing-subscriptions-usage-based-v1-use-cases-flat-fee-and-overages-2026-12-29.md"
  - "stripe-billing-subscriptions-usage-based-v1-use-cases-flat-fee-and-overages-2026-11-07.md"
  - "stripe-usage-based-billing-flat-fee-overages-2025.md"
tags: [stripe, billing, usage-based, meters, subscriptions, pricing, flat-fee, tiered]
---

## December 29, 2026 · Set up a flat fee and overages pricing model

Stripe’s Hypernian example combines a $100 monthly license with a graduated metered price on one subscription. A Billing Meter sums token usage, with the first 1,000 units included and overages billed in arrears.

- Create the sum meter first and attach it through `recurring.meter`. Use `customer_account` for a customer-configured Account or `customer` for a Customer. The test event shows `CUSTOMER_ID` only. For usage summaries, pass the Account ID as `customer` when using Accounts v2. Recent events can take time to appear in previews and summaries.
- The separate license is due upfront. The second invoice combines prior usage and the next license fee. Alternatively, set the first tier’s flat fee to $100 to bill the initial license at month-end.

> [!warning] Contradiction
> Line 64 says $0.04 per hundred units, while line 79 says $0.04 per unit starting at 1,001 and line 112 sets `tiers[1][unit_amount_decimal]=4` in USD. Confirm the intended billing unit before configuring the price.
> Line 223 says flexible mode omits metered lines without prior usage and creates an invoice only for backdated accrued usage or pending invoice items. It does not explain how that restriction applies to the upfront license at line 80. Do not assume the mixed subscription skips its first invoice. Classic mode shows zero-value metered lines.

On 2026-11-07, line 174 named Connect users for Accounts v2 general availability. On 2026-12-29, line 174 names Connect and Global Payouts. Both describe public preview for other Stripe users and require preview participants to specify a preview version. The Account creation example changed from `2026-10-28.preview` to `2026-12-16.preview` (line 191 in both). The subscription example renamed `CUSTOMERACCOUNT_ID` to `CUSTOMER_ACCOUNT_ID` without changing `customer_account` (line 245 in both). Quoting the summary argument at line 327 and revising the introduction at line 9 do not change the documented billing steps.

Evidence — [[raw/stripe-billing-subscriptions-usage-based-v1-use-cases-flat-fee-and-overages-2026-12-29|Set up a flat fee and overages pricing model, December 29]] · 2026-12-29 lines 49–57, 64–83 and 99–155 cover the meter and prices. Lines 172–201 and 219–257 cover Accounts v2 scope, version and subscription setup. Lines 280–284, 306 and 318–329 cover test usage, preview delays and summaries.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

End-to-end Hypernian example for a flat fee plus overages: a sum meter, graduated metered price with the first 1,000 units included, separate $100 monthly licensed price, and both prices on one subscription. The captured guide creates a Billing Meter, links it through `recurring.meter`, and submits meter events, despite `usage-based-v1` in its URL. This is a documented example, not a verified invoice or payment run.

## Key Details

### Two-product approach

**Product 1 — metered usage (overages):**
- `billing_scheme: 'tiered'`, `tiers_mode: 'graduated'`, `usage_type: 'metered'`
- Tiers: first 1,000 units at zero, then an API `unit_amount_decimal=4` in USD minor units; the Dashboard example says 0.04 USD per unit above 1,000. Both captures also contain contradictory prose saying 0.04 USD per hundred units, so the intended unit basis needs confirmation before implementation.
- References the sum meter via `recurring.meter`. The November curl example creates it at `/v1/billing/meters` and reports events at `/v1/billing/meter_events`.
- The May Node example used `Decimal.from()` for tier monetary values; the November curl example sends numeric form values. The Node syntax is example-specific, not a universal requirement.

**Product 2 — license fee (flat):**
- `billing_scheme: 'per_unit'`, `usage_type: 'licensed'`, `unit_amount_decimal=10000` for the $100 USD monthly example.
- No meter — standard recurring flat price. The May Node example expresses the amount as `Decimal.from('10000')`.

**Subscription:** Two items carry the licensed and usage price IDs. The November guide shows `customer_account` for a customer-configured Account and `customer` for a Customer object. The Accounts v2 API is generally available for Connect users and in public preview for other Stripe users; preview participants need a preview version. This is capture-specific eligibility guidance, not evidence that a particular account is enabled. The meter-event sample still uses `CUSTOMER_ID`, so it does not demonstrate an Account v2 event payload end to end.

### Invoice timing

In the guide's two-product example, the license fee is charged at the beginning of the month and the second invoice combines prior-month usage fees with the upcoming license fee. Under `billing_mode=flexible`, the first invoice excludes metered lines without prior usage; classic mode shows zero-value metered lines. The guide's separate statement that an invoice is created only for backdated usage or pending invoice items is ambiguous for a subscription that also has an upfront licensed price. Do not apply it as a blanket no-first-invoice rule for the mixed-price example. No invoice creation or payment was executed in this capture. Meter events and summaries process asynchronously.

### Alternative single-product approach

Set a $100 flat amount on the first graduated tier row to place the initial flat fee at period end alongside usage, instead of using the separate licensed-price example with an upfront fee.

> [!warning] Contradiction
> Both the May and November captures say 0.04 USD per hundred units in pricing prose, while their Dashboard tier examples say 0.04 USD per unit and their API tier amount is `unit_amount_decimal=4` for USD. The captures do not establish a resolved rate by live execution.

## Related

- [[stripe]] — company and payments platform context.
- [[stripe-usage-based-billing]] — usage-based billing concept and pricing model context.

## Raw Sources

- [[raw/stripe-billing-subscriptions-usage-based-v1-use-cases-flat-fee-and-overages-2026-12-29|December 29, 2026 · Set up a flat fee and overages pricing model]]

- [[raw/stripe-billing-subscriptions-usage-based-v1-use-cases-flat-fee-and-overages-2026-11-07]] — November 7, 2026 capture with curl examples and Accounts v2/Customers v1 paths.
- [[raw/stripe-usage-based-billing-flat-fee-overages-2025]] — historical May capture with Node SDK examples and the same rate wording conflict.
