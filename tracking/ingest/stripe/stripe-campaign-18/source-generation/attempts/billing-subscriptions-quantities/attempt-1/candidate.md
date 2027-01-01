---
title: "Stripe — Set Product or Subscription Quantities"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/quantities"
raw_files:
  - "stripe-billing-subscriptions-quantities-2026-11-07.md"
tags: [stripe, billing, subscriptions, pricing, quantity]
---

## Choose one Subscription or several

The November 7, 2026 [[stripe|Stripe]] guide separates multiple Prices on one Subscription, quantities of one item, and separate Subscriptions for one Customer. A multi-item Subscription combines same-currency Prices onto one invoice for the covered billing period and collects a single payment. Set an item’s `price` and pass `quantity` when it differs from one. The response fixture illustrates item-level Price and quantity. Its nested item `subscription` IDs differ from the outer Subscription ID, so use the fixture for field shape rather than identifier matching (raw lines 7–28, 30–117 and 120–130).

Fixed-price recurring service is billed at the beginning of the period. At renewal, a mixed fixed-and-metered example combines fixed service for the new period with metered usage from the prior period. For differing intervals, consult [[source-stripe-subscriptions-mixed-interval]]. A multi-product Subscription also supports discounts, taxes and trials. The capture shows subscription-level configuration and separately says a discount can target a specific item (raw lines 120–147).

> [!warning] Contradiction
> This guide gives a Subscription capacity of up to **100 items in flexible billing mode** and **20 in classic** (Quantities raw line 128). The separately captured [[source-stripe-api-subscriptions-create#Overview|Subscription Create API]] describes its required `items` request array as up to **20** without a mode qualification ([[raw/stripe-api-subscriptions-create-2026-11-07|Create API raw]] lines 252–253). The captures leave the maximum for a single flexible-mode Create request unresolved.

## Licensed quantity, tiers and transformation

Explicit item quantity belongs to Prices where `recurring[usage_type]=licensed`. Per-seat billing can use one unit Price multiplied by the item quantity. A change in quantity can prorate, and tiered pricing is a separate way to vary per-seat cost at a threshold (raw lines 150–174).

Price `transform_quantity` divides the reported value and rounds before applying per-unit pricing. It requires `billing_scheme=per_unit` and is incompatible with tiered pricing. The licensed example divides by 5 and rounds up, so 6 users produce two billable units. The metered example transforms usage at the end of the period, dividing by 1,000 and rounding down. That is a Metered Price calculation distinct from supplying an explicit licensed item quantity (raw lines 176–228).

## Independent Subscriptions and Customer lookup

Separate Subscription create calls for one Customer yield independent Subscription IDs, state, billing periods, invoices and charges, even when they use the same Price. Use one item quantity instead if the units should share the same Subscription (raw lines 230–254).

The guide illustrates the Customer’s `subscriptions` property as a list, while the [[source-stripe-api-customers-object#Response details|Customer Object reference]] describes it as an includable field omitted by default and requested with `expand`. Use the fixture for list shape and the object reference for the expansion contract (Quantities raw lines 256–292; [[raw/stripe-api-customers-object-2026-11-07|Customer Object raw]] lines 133–134).

## Related Pages

- [[stripe-subscriptions#Extensions]] — multi-product subscriptions and recurring pricing.
- [[source-stripe-api-subscriptions-create#Overview]] — endpoint-specific Create request.
- [[source-stripe-recurring-pricing-models#Pricing models]] — per-seat, tiered and usage-based pricing.
- [[source-stripe-per-seat-pricing#Key API Difference from Flat Rate]] — item quantity.
- [[source-stripe-subscriptions-prorations]] — quantity and price change prorations.
- [[source-stripe-api-subscriptions-list]] — query Subscription objects directly.

## Raw Sources

- [[raw/stripe-billing-subscriptions-quantities-2026-11-07|Stripe guide captured November 7, 2026]]
