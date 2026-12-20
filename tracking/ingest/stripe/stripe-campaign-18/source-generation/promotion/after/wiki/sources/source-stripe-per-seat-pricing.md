---
title: "Stripe — Set Up Per-Seat Pricing"
type: source
date_ingested: 2026-05-12
date_updated: 2026-11-24
original_format: webpage
canonical_url: "https://docs.stripe.com/subscriptions/pricing-models/per-seat-pricing"
raw_files:
  - "stripe-subscriptions-pricing-models-per-seat-pricing-2026-11-07.md"
  - "stripe-per-seat-pricing-2026.md"
tags: [stripe, subscriptions, per-seat, pricing, quantity]
---

## Summary

Per-seat pricing charges a recurring fixed amount per unit. The customer selects the number of seats and the merchant creates the Subscription with the recurring Price and seat count as the item’s `quantity`. Each unit represents a user or license.

## Key API Difference from Flat Rate

```js
stripe.subscriptions.create({
  customer: id,
  items: [{ price: per_seat_price_id, quantity: 12 }]  // ← quantity = number of seats
})
```

- [[source-stripe-billing-subscriptions-quantities#Licensed quantity, tiers and transformation]] — November per-seat quantity and transformation scope.

## Dashboard Start and Scheduling

Both captures illustrate creating a Product and recurring monthly Price, then selecting the customer and Price under **Billing → Subscriptions**. The Product description and Stripe Tax collection are optional in the illustrated flow.

- **May 12, 2026**: **Start subscription** starts immediately. For a scheduled start, switch to the classic editor and select **Schedule subscription**.
- **November 7, 2026**: **Start subscription** and **Schedule subscription** appear as alternative actions in the instructions. This guide omits the May classic-editor step. That difference leaves classic-editor availability and account rollout unresolved.

> [!note] Catalog editing in the dated guides
> Both per-seat walkthroughs say to edit the illustrated Product and Price before creating a Subscription with them. The November Products and Prices management guide allows later edits to permitted attributes and recommends a replacement Price for a new amount. An existing Price’s amount cannot be edited via the API. See [[source-stripe-products-prices]].

## Related Pages

- [[stripe-subscriptions]] — concept page
- [[source-stripe-flat-rate-pricing]] — Product, recurring Price and Subscription example without a seat quantity
- [[source-stripe-subscriptions-schedules]] — scheduled starts and phase configuration

## Raw Sources

- [[raw/stripe-subscriptions-pricing-models-per-seat-pricing-2026-11-07|November 7, 2026 per-seat guide]] — Dashboard start and schedule choices and REST examples
- [[raw/stripe-per-seat-pricing-2026|May 12, 2026 per-seat guide]] — classic-editor scheduling and Node.js examples
