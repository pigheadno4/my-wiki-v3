---
title: "Stripe — Tax Calculation object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/calculations/object"
raw_files:
  - "stripe-api-tax-calculations-object-2026-12-29.md"
  - "stripe-api-tax-calculations-object-2026-11-07.md"
tags: [stripe, api-v1, stripe-tax, tax-calculations]
---

## December 29, 2026 · The Tax Calculation object

Stripe Tax uses `tax_date` on the `tax.calculation` object to select applicable rules and rates. It interprets Unix epoch seconds in each taxing jurisdiction’s timezone.

- `tax_date` can be up to 31 days in the past or future. Stripe deploys tax changes before they take effect without a fixed lead time, so future rules and rates can differ from the calculation.
- `livemode` is `true` only for live objects and `false` otherwise, including in a sandbox.

On November 7, 2026, `tax_date` specified a timestamp without defining its unit or timezone treatment, and `livemode` described live and test modes (lines 117–118, 135–136). On December 29, 2026, Stripe specified Unix epoch seconds and jurisdiction-local interpretation, and explicitly included sandbox objects among non-live objects (lines 117–118, 135–136). The 31-day bounds and future-rate caveat were unchanged.

Evidence — [[raw/stripe-api-tax-calculations-object-2026-12-29|The Tax Calculation object, December 29]] · Attributes, lines 117–118 and 135–136.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines the `tax.calculation` object. `amount_total` is after tax in the smallest currency unit. `tax_amount_exclusive` is added on top of line prices, while `tax_amount_inclusive` is already included. `tax_breakdown` gives individual amounts. The Calculation can identify a Customer and shows customer details, with separate ship-from and shipping-cost fields (raw lines 91–109 and 120–133).

- [[source-stripe-api-tax-rates-object#October 2024 Acacia retail delivery fee tax type]] — 2024-10-28.acacia reference. retail_delivery_fee and flat-rate additions across Tax Rates, Tax Calculations and bulk Invoice line requests.

- [[source-stripe-api-tax-rates-object#November 2024 Acacia service tax type]] — 2024-11-20.acacia reference. service_tax on Tax Rates, bulk Invoice line requests and the listed calculation and transaction breakdowns.

- [[source-stripe-api-tax-rates-object#September 2026 Endive new Stripe Tax types]] — 2026-09-30.endive reference. Dated tax type enum additions across listed resources.

## Expiry and line items

`id` and `expires_at` are nullable. The latter is the Calculation's expiration time. The nullable `line_items` list is omitted by default and can be requested with `expand`. For the separate paginated read, see [[raw/stripe-api-tax-calculations-line-items-2026-11-07|List an unexpired Calculation's line items]]. Calculation lookup expiry and eligibility for recording a transaction are documented in their respective operations (raw lines 93–94 and 111–118).

`tax_date` selects the rules and rates at the timestamp, up to 31 days in the past or future. Future planned rates and rules can differ from those ultimately in effect, with no fixed tax-change deployment window. The non-live fixture shows an after-tax amount, shipping and jurisdiction entries. The example supplies neither a request API version nor evidence of current rates or payment (raw lines 9–89 and 135–136).

- [[source-stripe-api-tax-calculations-retrieve#September 2024 Acacia Tax Calculation retrieval window]] — September 2024 Acacia archival lookup and retrieval-life statement. The current expiry field and transaction creation have separate scopes.

## Related Pages

- [[stripe-tax#Payment Intents: Full Tax API]] — Calculation and recording context.
- [[source-stripe-api-tax-calculations-create]] and [[source-stripe-api-tax-calculations-retrieve]] — Calculation creation and lookup.
- [[source-stripe-api-tax-calculations-line-items-object]] — Calculation Line Item fields.
- [[source-stripe-checkout-collect-taxes#Record Transaction]] — Separate recording after payment.
- [[source-stripe-api-tax-transactions-create-reversal]] — Separate Tax Transaction reversal.

## Raw Sources

- [[raw/stripe-api-tax-calculations-object-2026-12-29|December 29, 2026 · The Tax Calculation object]]

- [[raw/stripe-api-tax-calculations-object-2026-11-07|Tax Calculation object API, captured 2026-11-07]]
