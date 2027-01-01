---
title: "PayPal developer portal · Integrate PayU using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/payu/orders-api"
raw_files:
  - "paypal-new/payu/orders-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

For merchant-controlled checkout, onboard the seller for PayU before accepting payments. Progressive onboarding is unsupported. Payers must be in Poland or Czechia and orders must use PLN or CZK. The JavaScript SDK has a separate guide. Refunds are outside scope (lines 15–26).

The server creates an Orders v2 `CAPTURE` order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` and the payer’s country code and full name. Redirect the payer using the returned `payer-action` link (lines 30–34, 79–86, 115).

PayPal captures on PayU approval, which can occur after checkout closes. The browser return is inconclusive. Verify webhook signatures server-side, match the order ID and fulfill only once on `PAYMENT.CAPTURE.COMPLETED`. On `PAYMENT.CAPTURE.DECLINED`, withhold fulfillment and suggest retrying or another method (lines 117–128).

## Integration detail

For a missed or delayed webhook, poll order details only as a fallback within API rate limits. A `COMPLETED` order alone is insufficient. Before reporting success or fulfilling, verify that every purchase unit has captures and every capture is `COMPLETED` (lines 160–168).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/payu/orders-api-2026-12-26|December 26, 2026 website snapshot]]
