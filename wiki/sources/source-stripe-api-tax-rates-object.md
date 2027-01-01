---
title: "November 2026 Tax Rate Object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax_rates/object"
raw_files:
  - "stripe-api-tax-rates-object-2026-12-29.md"
  - "stripe-changelog-endive-2026-09-30-stripe-tax-new-tax-types-2026-11-07.md"
  - "stripe-changelog-acacia-2024-10-28-tax-retail-delivery-fee-2026-11-07.md"
  - "stripe-changelog-acacia-2024-11-20-service-tax-2026-11-07.md"
  - "stripe-api-tax-rates-object-2026-11-07.md"
tags: [stripe, tax, tax-rates, api]
---

## December 29, 2026 · The Tax Rate object

Read `rate_type` as `percentage` for every Tax Rate created outside Stripe Tax. For rates created by Stripe Tax, it can be `null` when no tax applies to the location.

- `active` defaults to `true`. Inactive rates cannot be used for new applications or Checkout Sessions, but subscriptions and invoices already using them retain them.
- With `automatic_tax[enabled]=true`, `effective_percentage` reflects product taxability and the user’s registration to collect tax in the jurisdiction. `percentage` includes the statutory rate of non-taxable jurisdictions.

On November 7, 2026, `livemode` described live and test modes, and `rate_type` was documented as present only on rates created by Stripe Tax (lines 73–74, 82–89). On December 29, 2026, `livemode` remains `true` for live objects and explicitly covers all other environments, including sandboxes, with `false`. The same `flat_amount` and `percentage` values remain, but the location-based null case is scoped to Stripe Tax rates and all other rates always have `percentage` (lines 73–74, 82–89).

Evidence — [[raw/stripe-api-tax-rates-object-2026-12-29|The Tax Rate object, December 29]] · Attributes, lines 36–37, 51–58, 63–64, 73–74 and 79–89. The `tax_type` enum is at lines 94–179.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] Tax Rate object describes inclusive or exclusive tax and whether the rate is active. `active` defaults to true. When false, the rate is unavailable for new applications and Checkout Sessions. It still works for subscriptions and invoices that already use it (raw lines 28–40 and 57–58).

## Automatic tax fields

With `automatic_tax[enabled]=true`, nullable `effective_percentage` represents the rate actually used given product taxability and whether the user is registered to collect in the jurisdiction. The separate `percentage` field includes the statutory percentage of non-taxable jurisdictions under automatic tax (raw lines 51–52 and 79–80).

`rate_type` appears only on rates created by Stripe Tax. It distinguishes fixed `flat_amount` and `percentage`, and can be null if no tax applies to the location. The nullable `flat_amount` carries the amount and currency for a flat rate. `jurisdiction_level` is null for manually defined rates (raw lines 54–55, 63–71, and 82–89).

### October 2024 Acacia retail delivery fee tax type

The `2024-10-28.acacia` changelog describes representing retail delivery fees for tangible personal property in Minnesota and Colorado. The REST table adds `retail_delivery_fee` to `tax_type` on Tax Rate Create, Update and the Tax Rate object, on Invoice Add Lines and Update Lines `lines[].tax_amounts[].tax_rate_data`, and in Tax Calculation summary, shipping and calculation-line-item tax breakdown details (changelog raw lines 5–30, 95–102).

The separate field row adds `flat_amount` and `rate_type` to the Tax Rate object and to [[source-stripe-api-tax-calculations-object#Overview|Tax Calculation]] `tax_breakdown[].tax_rate_details`. The flat-rate addition is scoped to those response fields. The Python enum row also names an individual Invoice Line Item Update input, outside the REST change table's listed operations (changelog raw lines 24–30 and 36–45). See the release's linked jurisdiction guidance for rules beyond the API representation.

### November 2024 Acacia service tax type

The `2024-11-20.acacia` changelog adds `service_tax` as a `tax_type` value and describes its use for digital products in Malaysia. The REST table lists Tax Rate Create, Update and the object, Invoice Add Lines and Update Lines `lines[].tax_amounts[].tax_rate_data.tax_type`, and the shipping, summary and line-item breakdowns on the [[source-stripe-api-tax-calculations-object#Overview|Tax Calculation]] side (changelog raw lines 5–21, 63–70).

The REST table also labels a `Tax.Transaction.shipping_cost.tax_breakdown[].tax_rate_details.tax_type` entry. Its link goes to the Tax Calculation object and anchors to the top-level `tax_breakdown`, so it does not independently resolve transaction schema behavior. See the separate [[source-stripe-api-tax-transactions-object#Transaction type and fields|Tax Transaction object]] for navigation. The Python binding additionally lists individual Invoice Line Item Update. The November note gives no new flat-rate fields or jurisdiction-specific eligibility rule (changelog raw lines 21–59).

### September 2026 Endive new Stripe Tax types

The September 30, 2026 Endive changelog adds three types for US Stripe Tax. The REST table lists two distinct enum changes (raw lines 9–22).

- `digital_excise_tax`, `utility_users_tax`, and `recycling_fee` are added to `tax_rate_details.tax_type` in [[source-stripe-api-tax-calculations-object#Overview|Tax Calculation]] summary, shipping, and line-item tax breakdowns. On the [[source-stripe-api-tax-transactions-object#Transaction type and fields|Tax Transaction]] side, the listed change covers the shipping breakdown.
- `digital_excise_tax` and `utility_users_tax` are added to Tax Rate Create, Update, and object `tax_type` and to `tax_rate_data.tax_type` for Invoice Add Lines, Invoice Update Lines, and individual Invoice Line Item Update. The row omits `recycling_fee`.

SDK tables vary by language and surface. Direct REST uses `Stripe-Version: 2026-09-30.endive` for the upgrade. The capture gives no jurisdiction-specific collection or reporting obligation, registration eligibility, or Dashboard behavior (raw lines 24–75).

## Display fields and example

The rate’s `display_name` appears on the customer’s receipt email, PDF, and hosted invoice page. The `jurisdiction` label is used for reporting and can appear on the customer’s invoice. `description` is internal. The object fixture is non-live and leaves `country` and `state` null (raw lines 9–26 and 45–61). See raw lines 94–179 for the full tax-type enum.

## Related Pages

- [[stripe-tax#Manual Tax Rates (Legacy Alternative)]] — automatic and manual rate routes.
- [[source-stripe-checkout-manual-tax-rates#TaxRate Object]] — manual Checkout rates and their dedicated API sections.

## Related raw API references

- [[raw/stripe-api-tax-rates-2026-11-07|Tax Rates API family]] — operation and event map.

## Raw Sources

- [[raw/stripe-api-tax-rates-object-2026-12-29|December 29, 2026 · The Tax Rate object]]

- [[raw/stripe-changelog-endive-2026-09-30-stripe-tax-new-tax-types-2026-11-07|September 30, 2026 Endive new Stripe Tax types changelog]]
- [[raw/stripe-changelog-acacia-2024-10-28-tax-retail-delivery-fee-2026-11-07|Retail delivery fee tax type and flat rates, 2024-10-28.acacia]]
- [[raw/stripe-changelog-acacia-2024-11-20-service-tax-2026-11-07|Service Tax type, 2024-11-20.acacia]]
- [[raw/stripe-api-tax-rates-object-2026-11-07|Tax Rate object reference, captured 2026-11-07]]
