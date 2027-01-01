---
title: "Stripe API: Climate Orders Overview"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/climate/order"
raw_files:
  - "stripe-climate-orders-2026-11-07.md"
  - "stripe-climate-orders-webhooks-2026-11-07.md"
  - "stripe-api-climate-order-2026-11-07.md"
tags: [stripe, climate, carbon-removal, orders, api]
---

## Overview

The November 7, 2026 [[stripe]] Climate Orders API overview describes an order as intent to purchase a Climate product. The overview says order creation deducts payment from the merchant balance. Creation and delivery have distinct events (overview raw lines 29–46). The separate order object reference also documents `awaiting_funds` when an attached funding source is awaiting settlement. The two references do not explain how this state relates to the overview's balance debit (object raw lines 112–125).

- [[raw/stripe-climate-2026-11-07]] — Dated Stripe Climate overview and product navigation.

- [[source-stripe-climate-commitments#November 2026 Climate Commitments]] — Dated Climate Commitments enrollment, contribution and reporting guide.

- [[source-stripe-climate-orders-how-it-works#November 2026 Climate Orders lifecycle]] — Dated Climate Orders lifecycle, cancellation and delivery evidence.

### November 2026 Climate Orders product guide

The November 7, 2026 product guide describes buying carbon removal from Frontier's offtake portfolio through the Climate API or manually in the Dashboard. It lists availability in the US, EU, CA, GB, JP, LI and NO and lists inventory for immediate and future delivery (raw lines 5–14). The capture gives no market-by-market eligibility criteria or inventory guarantee.

The guide describes portfolio or individual-supplier purchases and verification by both Frontier and an independent third party before delivery (lines 16–22). It does not establish delivery or verification for a particular order. See [[source-stripe-api-climate-product-object]] for the Product object lookup and [[source-stripe-climate-commitments]] for revenue-share participation.

## Order events

The overview maps `climate.order.created`, `climate.order.delivered`, `climate.order.delayed` and `climate.order.canceled` to the corresponding order actions. `climate.order.product_substituted` indicates replacement of the order's product (overview raw lines 29–44).

- [[source-stripe-api-climate-order-cancel]] — Order cancellation, refunds and notices.

- [[source-stripe-api-climate-order-create]] — Order creation and Stripe balance debit.

- [[source-stripe-api-climate-order-object]] — Order status, delivery and reporting fields.

- [[source-stripe-api-climate-order-update]] — Order updates.

- [[raw/stripe-climate-2026-11-07]] — Dated Stripe Climate overview and product navigation.

- [[source-stripe-climate-orders-quickstart#November 2026 Climate Orders quickstart]] — Dated order creation quickstart and delivery tracking entry points.

### November 2026 Climate Orders webhook events

The November 7, 2026 webhook guide distinguishes product inventory from order status. `climate.product.created` marks a new Frontier inventory product. For a price change, Stripe says it emails two weeks in advance and sends `climate.product.pricing_updated` when the price changes. Confirmed order prices stay fixed. Availability changes use that same event without the email (raw lines 9–19).

`climate.order.delivered` confirms Frontier received and verified the supplier delivery and describes retirement for the buyer or designated beneficiary. The event's 30-day-from-order window applies to spot purchases. The separate [[source-stripe-climate-orders-how-it-works#Delivery, retirement and claims|lifecycle guide]] documents retirement in Frontier's name if the buyer cannot be named on the registry (webhook lines 21–27 and lifecycle line 65).

The delay event reports `expected_delivery_year`. The webhook guide's delay and individual-supplier substitution notices run at least 60 days before delivery-year end and give a 30-day cancellation choice for a full refund. The guide describes a separate Frontier cancellation decision at least 60 days before the order is due and a full refund if it cannot fulfill within two years of the original expected delivery date. See [[source-stripe-api-climate-order-cancel#Refund and notice conditions]] for the API cancellation and overlapping notice/refund scopes (webhook lines 29–43). The guide gives no observed event delivery or fulfillment outcome.

## Raw Sources

- [[raw/stripe-climate-orders-2026-11-07|Climate Orders product guide, 2026-11-07]]
- [[raw/stripe-climate-orders-webhooks-2026-11-07|Climate Orders webhook events, 2026-11-07]]
- [[raw/stripe-api-climate-order-2026-11-07|Climate Orders API overview, 2026-11-07]]
- [[raw/stripe-api-climate-order-object-2026-11-07|Climate Order object and status reference, 2026-11-07]]

## Related raw API references

- [[raw/stripe-api-climate-order-create-2026-11-07|Create a Climate Order]]
- [[raw/stripe-api-climate-order-update-2026-11-07|Update a Climate Order]]
- [[raw/stripe-api-climate-order-retrieve-2026-11-07|Retrieve a Climate Order]]
- [[raw/stripe-api-climate-order-list-2026-11-07|List Climate Orders]]
- [[raw/stripe-api-climate-order-cancel-2026-11-07|Cancel a Climate Order]]
- [[raw/stripe-climate-orders-webhooks-2026-11-07|Climate Order webhooks guide]]

- [[raw/stripe-climate-orders-order-carbon-removal-2026-11-07]] — Exact dated API-versus-Dashboard order guide chooser.

