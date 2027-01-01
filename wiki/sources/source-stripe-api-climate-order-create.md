---
title: "Stripe API: Create a Climate Order"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/climate/order/create"
raw_files:
  - "stripe-api-climate-order-create-2026-12-29.md"
  - "stripe-api-climate-order-create-2026-11-07.md"
tags: [stripe, climate, carbon-removal, orders, api]
---

## December 29, 2026 · Create an order

Stripe processes a Climate order immediately after creation and deducts payment from your Stripe balance. Use `amount` to set a budget including fees or `metric_tons` to request a quantity of carbon removal.

- Supply the required Climate `product` ID. Set `amount` as an integer in the order currency’s smallest unit or `metric_tons` as a decimal string. Stripe orders the largest quantity that fits the budget, so currency rounding can make the total differ slightly.
- If supplied, `currency` must be a lowercase three-letter ISO code supported for settlement on your account. Otherwise Stripe uses the account’s default currency.

On 2026-11-07, `amount` was described as an amount of carbon removal units (lines 55–56). On 2026-12-29, Stripe clarified that it represents a monetary budget including fees, specified in the currency’s smallest unit, and explained quantity selection and rounding (lines 55–56). Both captures require `product` and either `amount` or `metric_tons` (lines 52–56 and 67–68). The cURL example changed from `2026-10-28.endive` to `2026-12-16.endive` and added a trailing colon to the secret-key argument (both captures, lines 13–14).

Evidence — [[raw/stripe-api-climate-order-create-2026-12-29|Create an order, December 29]] · Create an order, line 7. Parameters, lines 52–62 and 67–68. Returns, lines 70–72.

Related — [[stripe]] · [[stripe-climate]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe]] reference documents `POST /v1/climate/orders` and returns a new Climate Order. Stripe says it processes the order immediately after creation and deducts payment from the Stripe balance (raw lines 5–17 and 70–72). See the [[source-stripe-api-climate-order|Climate Orders API overview]] for the distinction between creation and delivery. The [[source-stripe-api-balance-balance-object|Balance object reference]] is the separate balance field route.

- [[source-stripe-climate-orders-quickstart#November 2026 Climate Orders quickstart]] — Dated order creation quickstart and delivery tracking entry points.

## Creation fields

- A Climate product ID is required. Specify quantity using the integer `amount` or the decimal-string `metric_tons` (raw lines 50–56 and 67–68).
- A supplied `currency` must be a lowercase, supported settlement currency for the account. Omitting it uses the account's default currency. The publicly shareable `beneficiary` defaults to the Stripe account if omitted (raw lines 58–62).

The secret-key cURL example uses API version `2026-10-28.endive` and `metric_tons=0.01`. It shows a test-mode `confirmed` order with an expected delivery year, no `delivered_at` timestamp and empty delivery details (raw lines 9–17 and 19–48).

## Raw Sources

- [[raw/stripe-api-climate-order-create-2026-12-29|December 29, 2026 · Create an order]]

- [[raw/stripe-api-climate-order-create-2026-11-07|Create a Climate Order API, 2026-11-07]]
