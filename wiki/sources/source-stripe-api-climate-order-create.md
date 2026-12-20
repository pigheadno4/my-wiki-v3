---
title: "Stripe API: Create a Climate Order"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/climate/order/create"
raw_files:
  - "stripe-api-climate-order-create-2026-11-07.md"
tags: [stripe, climate, carbon-removal, orders, api]
---

## Overview

The November 7, 2026 [[stripe]] reference documents `POST /v1/climate/orders` and returns a new Climate Order. Stripe says it processes the order immediately after creation and deducts payment from the Stripe balance (raw lines 5–17 and 70–72). See the [[source-stripe-api-climate-order|Climate Orders API overview]] for the distinction between creation and delivery. The [[source-stripe-api-balance-balance-object|Balance object reference]] is the separate balance field route.

- [[source-stripe-climate-orders-quickstart#November 2026 Climate Orders quickstart]] — Dated order creation quickstart and delivery tracking entry points.

## Creation fields

- A Climate product ID is required. Specify quantity using the integer `amount` or the decimal-string `metric_tons` (raw lines 50–56 and 67–68).
- A supplied `currency` must be a lowercase, supported settlement currency for the account. Omitting it uses the account's default currency. The publicly shareable `beneficiary` defaults to the Stripe account if omitted (raw lines 58–62).

The secret-key cURL example uses API version `2026-10-28.endive` and `metric_tons=0.01`. It shows a test-mode `confirmed` order with an expected delivery year, no `delivered_at` timestamp and empty delivery details (raw lines 9–17 and 19–48).

## Raw Sources

- [[raw/stripe-api-climate-order-create-2026-11-07|Create a Climate Order API, 2026-11-07]]
