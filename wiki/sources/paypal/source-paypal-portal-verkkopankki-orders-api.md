---
title: "PayPal developer portal · Integrate Verkkopankki using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/verkkopankki/orders-api"
raw_files:
  - "paypal-new/verkkopankki/orders-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The Verkkopankki Orders v2 guide covers server-side checkout for EUR orders from payers in Finland. Onboard sellers before accepting payments. Progressive onboarding is unsupported. Collect the payer’s full name and email, obtain sandbox credentials and an access token, and configure a webhook listener (lines 15–31).

Create the order with `CAPTURE` and `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. Redirect the payer using the returned `payer-action` link. PayPal captures on approval. The payer’s return does not confirm payment (lines 35, 85, 115–117).

Verify webhook signatures on the server and match the order ID. Fulfill only once on `PAYMENT.CAPTURE.COMPLETED`. On `PAYMENT.CAPTURE.DECLINED`, withhold fulfillment and ask the payer to retry or choose another method (lines 121–128).

## Integration detail

If a webhook is missed or delayed, use `GET /v2/checkout/orders/{id}` to check order status. Poll only as a fallback and observe API rate limits (December lines 158–168).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/verkkopankki/orders-api-2026-12-26|December 26, 2026 website snapshot]]
