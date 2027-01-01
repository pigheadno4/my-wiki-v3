---
title: "Stripe — Set Product or Subscription Quantities"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/quantities"
raw_files:
  - "stripe-billing-subscriptions-quantities-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-08-26-flexible-subscription-item-limits-2026-11-07.md"
  - "stripe-billing-subscriptions-quantities-2026-11-07.md"
tags: [stripe, billing, subscriptions, pricing, quantity]
---

## December 29, 2026 · Set product or subscription quantities

Stripe’s guide explains how to group same-currency products on one subscription, set licensed item quantities or create independent subscriptions for one customer. The metered email example now instructs you to create a meter before creating the Price.

- Set `items[][quantity]` for licensed Prices. Separate subscriptions have independent billing periods, invoices and charges even when they share a Price.
- `transform_quantity` requires `billing_scheme=per_unit` and is incompatible with tiered pricing. The metered email example sums email counts and rounds down to full groups of 1,000 at period end, charging 0.10 USD per group.
- When adapting the trial example, supply your tax rate ID and replace the sample `trial_end` with a future Unix timestamp.

> [!warning] Contradiction
> The December 29 guide lists 100 subscription items in flexible billing mode and 20 in classic mode (line 128). The earlier wiki records an unqualified 20-item `items` request limit in the November 7 Subscription Create reference. The guide leaves the maximum for a single flexible Create request unresolved.

On November 7, 2026, the metered email Price example omitted meter setup and `recurring[meter]` (lines 209–228). On December 29, 2026, it directs you to create a `sum` meter first and pass its ID in `recurring[meter]` (lines 209–231). Both examples divide by 1,000 and round down. The December trial example also replaces the literal tax rate ID with a placeholder and explicitly directs you to replace the unchanged sample timestamp with a future Unix timestamp (November 7 and December 29, lines 136–144). These are documentation changes, with no stated API behavior change.

Evidence — [[raw/stripe-billing-subscriptions-quantities-2026-12-29|Set product or subscription quantities, December 29]] · December 29, 2026, Billing periods with multiple prices, lines 120–130. Discounts, taxes, and trial periods, lines 132–148. Multiple quantities of a subscription, lines 150–170. Quantity transformation and Metered usage, lines 176–231. Multiple subscriptions, lines 233–257.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Choose one Subscription or several

The November 7, 2026 [[stripe|Stripe]] guide separates multiple Prices on one Subscription, quantities of one item, and separate Subscriptions for one Customer. A multi-item Subscription combines same-currency Prices onto one invoice for the covered billing period and collects a single payment. Set an item’s `price` and pass `quantity` when it differs from one. The response fixture illustrates item-level Price and quantity. Its nested item `subscription` IDs differ from the outer Subscription ID, so use the fixture for field shape rather than identifier matching (raw lines 7–28, 30–117 and 120–130).

Fixed-price recurring service is billed at the beginning of the period. At renewal, a mixed fixed-and-metered example combines fixed service for the new period with metered usage from the prior period. For differing intervals, consult [[source-stripe-subscriptions-mixed-interval]]. A multi-product Subscription also supports discounts, taxes and trials. The capture shows subscription-level configuration and separately says a discount can target a specific item (raw lines 120–147).

> [!warning] Contradiction
> This guide gives a Subscription capacity of up to **100 items in flexible billing mode** and **20 in classic** (Quantities raw line 128). The separately captured [[source-stripe-api-subscriptions-create#Overview|Subscription Create API]] describes its required `items` request array as up to **20** without a mode qualification ([[raw/stripe-api-subscriptions-create-2026-11-07|Create API raw]] lines 252–253). The captures leave the maximum for a single flexible-mode Create request unresolved.

### August 2026 Dahlia flexible subscription item limits

The August 26, 2026 Dahlia changelog raises the item limit from 20 to 100 for subscriptions and [[source-stripe-subscriptions-schedules#Phase attributes|subscription schedules]] using flexible billing. Its Impact text explicitly describes up to 100 items on flexible Subscription Create and Update. The release says the increase applies to all API versions. The general REST upgrade instructions separately specify `Stripe-Version: 2026-08-26.dahlia`. The note gives no per-phase counting rules for schedules or limit error shape. (Changelog raw lines 9–24.)

> [!warning] Contradiction
> The August changelog describes up to 100 on flexible Subscription Create. The separately captured November [[source-stripe-api-subscriptions-create#Overview|Subscription Create API]] still specifies an unqualified 20-item `items` request limit. This leaves the effective limit for one flexible Create request unresolved across those references. (Changelog raw lines 9–13 and [[raw/stripe-api-subscriptions-create-2026-11-07|Create API raw]] lines 252–253.)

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

- [[raw/stripe-billing-subscriptions-quantities-2026-12-29|December 29, 2026 · Set product or subscription quantities]]

- [[raw/stripe-changelog-dahlia-2026-08-26-flexible-subscription-item-limits-2026-11-07|August 26, 2026 Dahlia flexible subscription item limits changelog]]
- [[raw/stripe-billing-subscriptions-quantities-2026-11-07|Stripe guide captured November 7, 2026]]
