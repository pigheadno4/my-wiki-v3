---
title: "Stripe API: Climate Orders Overview"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/climate/order"
raw_files:
  - "stripe-climate-orders-2026-11-07.md"
  - "stripe-api-climate-order-2026-11-07.md"
tags: [stripe, climate, carbon-removal, orders, api]
---

## Overview

The November 7, 2026 [[stripe]] Climate Orders API overview describes an order as intent to purchase a Climate product. The overview says order creation deducts payment from the merchant balance. Creation and delivery have distinct events (overview raw lines 29–46). The separate order object reference also documents `awaiting_funds` when an attached funding source is awaiting settlement. The two references do not explain how this state relates to the overview's balance debit (object raw lines 112–125).

### November 2026 Climate Orders product guide

The November 7, 2026 product guide describes buying carbon removal from Frontier's offtake portfolio through the Climate API or manually in the Dashboard. It lists availability in the US, EU, CA, GB, JP, LI and NO and lists inventory for immediate and future delivery (raw lines 5–14). The capture gives no market-by-market eligibility criteria or inventory guarantee.

The guide describes portfolio or individual-supplier purchases and verification by both Frontier and an independent third party before delivery (lines 16–22). It does not establish delivery or verification for a particular order. See [[source-stripe-api-climate-product-object]] for the Product object lookup and [[source-stripe-climate-commitments]] for revenue-share participation.

## Order events

The overview maps `climate.order.created`, `climate.order.delivered`, `climate.order.delayed` and `climate.order.canceled` to the corresponding order actions. `climate.order.product_substituted` indicates replacement of the order's product (overview raw lines 29–44).

- [[source-stripe-api-climate-order-cancel]] — Order cancellation, refunds and notices.

- [[source-stripe-api-climate-order-create]] — Order creation and Stripe balance debit.

- [[source-stripe-api-climate-order-object]] — Order status, delivery and reporting fields.

- [[source-stripe-api-climate-order-update]] — Order updates.

## Raw Sources

- [[raw/stripe-climate-orders-2026-11-07|Climate Orders product guide, 2026-11-07]]
- [[raw/stripe-api-climate-order-2026-11-07|Climate Orders API overview, 2026-11-07]]
- [[raw/stripe-api-climate-order-object-2026-11-07|Climate Order object and status reference, 2026-11-07]]

## Related raw API references

- [[raw/stripe-api-climate-order-create-2026-11-07|Create a Climate Order]]
- [[raw/stripe-api-climate-order-update-2026-11-07|Update a Climate Order]]
- [[raw/stripe-api-climate-order-retrieve-2026-11-07|Retrieve a Climate Order]]
- [[raw/stripe-api-climate-order-list-2026-11-07|List Climate Orders]]
- [[raw/stripe-api-climate-order-cancel-2026-11-07|Cancel a Climate Order]]
- [[raw/stripe-climate-orders-webhooks-2026-11-07|Climate Order webhooks guide]]
