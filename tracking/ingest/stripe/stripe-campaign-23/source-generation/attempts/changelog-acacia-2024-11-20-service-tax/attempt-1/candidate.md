---
title: "November 2026 Tax Rate Object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax_rates/object"
raw_files:
  - "stripe-changelog-acacia-2024-11-20-service-tax-2026-11-07.md"
  - "stripe-api-tax-rates-object-2026-11-07.md"
tags: [stripe, tax, tax-rates, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] Tax Rate object describes inclusive or exclusive tax and whether the rate is active. `active` defaults to true. When false, the rate is unavailable for new applications and Checkout Sessions. It still works for subscriptions and invoices that already use it (raw lines 28–40 and 57–58).

## Automatic tax fields

With `automatic_tax[enabled]=true`, nullable `effective_percentage` represents the rate actually used given product taxability and whether the user is registered to collect in the jurisdiction. The separate `percentage` field includes the statutory percentage of non-taxable jurisdictions under automatic tax (raw lines 51–52 and 79–80).

`rate_type` appears only on rates created by Stripe Tax. It distinguishes fixed `flat_amount` and `percentage`, and can be null if no tax applies to the location. The nullable `flat_amount` carries the amount and currency for a flat rate. `jurisdiction_level` is null for manually defined rates (raw lines 54–55, 63–71, and 82–89).

### November 2024 Acacia service tax type

The `2024-11-20.acacia` changelog adds `service_tax` as a `tax_type` value and describes its use for digital products in Malaysia. The REST table lists Tax Rate Create, Update and the object, Invoice Add Lines and Update Lines `lines[].tax_amounts[].tax_rate_data.tax_type`, and the shipping, summary and line-item breakdowns on the [[source-stripe-api-tax-calculations-object#Overview|Tax Calculation]] side (changelog raw lines 5–21, 63–70).

The REST table also labels a `Tax.Transaction.shipping_cost.tax_breakdown[].tax_rate_details.tax_type` entry. Its link goes to the Tax Calculation object and anchors to the top-level `tax_breakdown`, so it does not independently resolve transaction schema behavior. See the separate [[source-stripe-api-tax-transactions-object#Transaction type and fields|Tax Transaction object]] for navigation. The Python binding additionally lists individual Invoice Line Item Update. The November note gives no new flat-rate fields or jurisdiction-specific eligibility rule (changelog raw lines 21–59).

## Display fields and example

The rate’s `display_name` appears on the customer’s receipt email, PDF, and hosted invoice page. The `jurisdiction` label is used for reporting and can appear on the customer’s invoice. `description` is internal. The object fixture is non-live and leaves `country` and `state` null (raw lines 9–26 and 45–61). See raw lines 94–179 for the full tax-type enum.

## Related Pages

- [[stripe-tax#Manual Tax Rates (Legacy Alternative)]] — automatic and manual rate routes.
- [[source-stripe-checkout-manual-tax-rates#TaxRate Object]] — manual Checkout rates and their dedicated API sections.

## Related raw API references

- [[raw/stripe-api-tax-rates-2026-11-07|Tax Rates API family]] — operation and event map.

## Raw Sources

- [[raw/stripe-changelog-acacia-2024-11-20-service-tax-2026-11-07|Service Tax type, 2024-11-20.acacia]]
- [[raw/stripe-api-tax-rates-object-2026-11-07|Tax Rate object reference, captured 2026-11-07]]
