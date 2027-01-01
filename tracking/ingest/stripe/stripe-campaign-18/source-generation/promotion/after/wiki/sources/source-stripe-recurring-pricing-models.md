---
title: "Stripe — Recurring Pricing Models"
type: source
date_ingested: 2026-05-12
date_updated: 2026-11-22
canonical_url: "https://docs.stripe.com/products-prices/pricing-models"
original_format: webpage
raw_files:
  - "stripe-products-prices-pricing-models-2026-11-07.md"
  - "stripe-recurring-pricing-models-2026.md"
tags: [stripe, subscriptions, pricing-models, flat-rate, per-seat, tiered, usage-based]
---

## Summary

[[stripe]] describes four pricing models for recurring subscriptions. Products represent what the business sells. Prices define how much it charges, the currency and the recurring billing period. The May 12 and November 7, 2026 overviews retain the same four models.

## Pricing models

| Model | Description |
| --- | --- |
| **Flat rate** | Customers choose a service tier, such as Basic, Starter or Enterprise, at a flat price. |
| **Per-seat** | Each unit represents one user or license. |
| **Tiered** | The unit cost can vary with quantity or usage. Volume-based pricing applies the rate of the tier reached to all units. Graduated pricing calculates the charge for units in each tier and sums the tier charges. |
| **Usage-based** | Customers pay based on use, for example through a fixed fee plus overage, pay as you go or credit burndown. |

Both overview captures use shorthand that pairs quantity with volume-based pricing and usage with graduated pricing. The separately captured [tiered-pricing guide](https://docs.stripe.com/subscriptions/pricing-models/tiered-pricing) supports quantity or usage as tier inputs and distinguishes the two calculations. See [[source-stripe-tiered-pricing]] for the implementation details.

- [[source-stripe-billing-subscriptions-quantities#Licensed quantity, tiers and transformation]] — November licensed quantity, tiers and transformation example.

- [[source-stripe-billing-subscriptions-usage-based-legacy-pricing-models]] — Dated legacy Usage Records pricing guide, including mixed invoices and legacy tiers.

## Dated usage-based route

The May overview linked to the [subscriptions usage-based pricing guide](https://docs.stripe.com/subscriptions/pricing-models/usage-based-pricing.md). The November overview instead links to the [Billing usage-based overview](https://docs.stripe.com/billing/usage-based.md). The separate November destination introduces Metronome and routes readers to Stripe integration, architecture and migration guidance. The retargeted link establishes a documentation route. It leaves migration obligations, eligibility, and the availability or retirement of the May destination unspecified.

## Related Pages

- [[stripe-subscriptions]] — subscription design and lifecycle.
- [[source-stripe-subscriptions-design-integration]] — pricing model examples and the integration design choices.
- [[source-stripe-usage-based-pricing]] — separate usage-based implementation guide.

## Raw Sources

- [[raw/stripe-products-prices-pricing-models-2026-11-07]] — full pricing models overview captured 2026-11-07 (22 lines).
- [[raw/stripe-recurring-pricing-models-2026]] — historical overview captured 2026-05-12 (21 lines).
