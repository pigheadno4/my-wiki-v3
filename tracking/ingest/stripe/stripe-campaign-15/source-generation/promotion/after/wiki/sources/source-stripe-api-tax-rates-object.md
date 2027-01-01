---
title: "November 2026 Tax Rate Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax_rates/object"
raw_files:
  - "stripe-api-tax-rates-object-2026-11-07.md"
tags: [stripe, tax, tax-rates, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] Tax Rate object describes inclusive or exclusive tax and whether the rate is active. `active` defaults to true. When false, the rate is unavailable for new applications and Checkout Sessions. It still works for subscriptions and invoices that already use it (raw lines 28–40 and 57–58).

## Automatic tax fields

With `automatic_tax[enabled]=true`, nullable `effective_percentage` represents the rate actually used given product taxability and whether the user is registered to collect in the jurisdiction. The separate `percentage` field includes the statutory percentage of non-taxable jurisdictions under automatic tax (raw lines 51–52 and 79–80).

`rate_type` appears only on rates created by Stripe Tax. It distinguishes fixed `flat_amount` and `percentage`, and can be null if no tax applies to the location. The nullable `flat_amount` carries the amount and currency for a flat rate. `jurisdiction_level` is null for manually defined rates (raw lines 54–55, 63–71, and 82–89).

## Display fields and example

The rate’s `display_name` appears on the customer’s receipt email, PDF, and hosted invoice page. The `jurisdiction` label is used for reporting and can appear on the customer’s invoice. `description` is internal. The object fixture is non-live and leaves `country` and `state` null (raw lines 9–26 and 45–61). See raw lines 94–179 for the full tax-type enum.

## Related Pages

- [[stripe-tax#Manual Tax Rates (Legacy Alternative)]] — automatic and manual rate routes.
- [[source-stripe-checkout-manual-tax-rates#TaxRate Object]] — manual Checkout rates and their dedicated API sections.

## Related raw API references

- [[raw/stripe-api-tax-rates-2026-11-07|Tax Rates API family]] — operation and event map.

## Raw Sources

- [[raw/stripe-api-tax-rates-object-2026-11-07|Tax Rate object reference, captured 2026-11-07]]
