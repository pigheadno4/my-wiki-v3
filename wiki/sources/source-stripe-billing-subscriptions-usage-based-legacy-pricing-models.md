---
title: "Stripe — Model Pricing with Legacy Usage Records"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based-legacy/pricing-models"
raw_files:
  - "stripe-billing-subscriptions-usage-based-legacy-pricing-models-2026-11-07.md"
tags: [stripe, billing, usage-records, subscriptions, pricing]
---

## Licensed quantity and legacy metered usage

The November 7, 2026 [[stripe|Stripe]] guide describes pricing with the legacy **Usage Records API**. Licensed quantity is set on the Subscription Item at creation or update and persists until changed. Recurring charges use the Price amount times quantity. The Dashboard’s Standard and Package options in this capture both map to licensed usage. Metered usage is reported through Usage Records and billed in arrears based on consumption for the period (raw lines 9–39).

## Graduated rates and combined prices

The conferencing example creates a metered monthly Price with graduated tiers and supplies its Price ID on subscription creation. The examples teach the Price and Subscription structure (raw lines 41–115).

> [!warning] Contradiction
> The prose advertises USD 0.07 per minute. The Dashboard table uses USD 0.25, 0.20 and 0.15 with upper bounds at 60 and 120, while the API uses minor-unit values 500, 400 and 100 with upper bounds at 5 and 10. The capture supplies no single verified set of rates or thresholds for that model (raw lines 43, 56–64 and 87–106).

For a base fee plus licensed seats, the guide uses two Prices and separate items. The worked fixture has a USD 5 monthly base plus three seats at USD 15 each, totaling USD 50 monthly. The lead-in mentions tiering above 50 users, but the displayed flat per-seat Price has no tiers or threshold. A flat-fee-plus-metered example likewise uses two Prices, with usage reported separately. Its Subscription fixture supplies `quantity=1` on the metered item. The fixture does not establish whether that input is valid for metered quantities (raw lines 126–221).

## Decimal unit amounts

Use `unit_amount_decimal` in place of `unit_amount` when the value must be expressed in fractional **minor units**. The capture states a maximum of 12 decimal places and documents use for Prices, tiers and Invoice Items. For a fractional amount, the integer response field can be `null`. An integral value sent through the decimal field can populate both fields. Update event consumers that rely on the integer field to read `unit_amount_decimal` when using fractional pricing (raw lines 224–236).

## Related Pages

- [[stripe-usage-based-billing#Pricing Models]] — basic usage pricing and scope distinctions.
- [[source-stripe-billing-subscriptions-usage-based-legacy]] — legacy reporting and aggregation.
- [[source-stripe-billing-subscriptions-usage-based-legacy-migration-guide]] — migration to Billing Meters.
- [[source-stripe-recurring-pricing-models#Pricing models]] — recurring pricing choices.
- [[source-stripe-api-prices-object]] — Price amount field reference.

## Raw Sources

- [[raw/stripe-billing-subscriptions-usage-based-legacy-pricing-models-2026-11-07|Stripe guide captured November 7, 2026]]
