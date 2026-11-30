---
title: "Stripe API: Update a Climate Order"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/climate/order/update"
raw_files:
  - "stripe-api-climate-order-update-2026-11-07.md"
tags: [stripe, climate, carbon-removal, orders, api]
---

## Overview

The November 7, 2026 [[stripe]] reference documents `POST /v1/climate/orders/{id}`. The required ID selects an existing Climate Order. The API sets the supplied parameters and returns the updated order (Update raw lines 5–16 and 51–64). See the [[source-stripe-api-climate-order|Climate Orders API overview]] for the operation family.

## Beneficiary and metadata

`beneficiary` is an optional, publicly shareable reference to the end beneficiary of the carbon removal. The reference assumes the Stripe account when no beneficiary is set. To clear a metadata key, post an empty value for that key. To clear the entire map, post an empty value for `metadata` (Update raw lines 56–60).

The secret-key cURL example uses API version `2026-10-28.endive` and shows an `order_id` metadata value on a response for a confirmed test-mode order  (Update raw lines 9–49). See the [[source-stripe-api-climate-order-object#Status and delivery|Climate Order object]] for delivery and certificate fields. The separate lifecycle guide describes retiring delivered units on the buyer's or beneficiary's behalf where possible, and in Frontier's name if the buyer cannot be named on the registry (lifecycle raw lines 58–67).

## Raw Sources

- [[raw/stripe-api-climate-order-update-2026-11-07|Update a Climate Order API, 2026-11-07]]
- [[raw/stripe-climate-orders-how-it-works-2026-11-07|How Climate Orders work, 2026-11-07]]
