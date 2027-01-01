---
title: "PayPal developer portal · Integrate OVO using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/ovo/orders-v2-api"
raw_files:
  - "paypal-new/ovo/orders-v2-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The December 26, 2026 OVO Orders v2 guide covers merchant-controlled checkout without the JavaScript SDK. Request OVO approval. Partners must onboard sellers before payment. Payers must be in Indonesia and orders must use IDR. OVO does not support refunds (lines 15–29).

Collect the payer’s full name, email and phone. The server creates a `CAPTURE` order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` for automatic capture. Redirect to the returned `payer-action` link (lines 35–39, 132, 205).

The guide warns to await a verified `PAYMENT.CAPTURE.COMPLETED` webhook before fulfillment. A payer return proves nothing. Yet for missed or delayed webhooks, it describes fallback polling and requires capture status `COMPLETED`, not order status alone (lines 31, 138–150, 182–192).

## Integration detail

For OVO Orders v2, match capture webhooks to the order using `resource.supplementary_data.related_ids.order_id`, but use `resource.id` for `CHECKOUT.ORDER.DECLINED`. If capture is declined, withhold fulfillment and ask the payer to start a new order (December lines 142–150).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/ovo/orders-v2-api-2026-12-26|December 26, 2026 website snapshot]]
