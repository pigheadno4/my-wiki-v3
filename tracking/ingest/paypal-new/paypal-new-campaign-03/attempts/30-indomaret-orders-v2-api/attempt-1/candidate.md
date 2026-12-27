---
title: "PayPal developer portal · Integrate Indomaret using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/indomaret/orders-v2-api"
raw_files:
  - "paypal-new/indomaret/orders-v2-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The December 26, 2026 Indomaret Orders v2 guide covers merchant-controlled checkout without the JavaScript SDK. Request approval, use IDR for payers in Indonesia and collect their full name, email and phone. Partners must onboard sellers before payment. Indomaret does not support refunds (lines 15–29).

The merchant server creates an auto-capture order with `CAPTURE` and `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. Redirect the payer using the returned `payer-action` link. PayPal displays a code for cash payment in store (lines 39, 95, 131–137, 204).

The guide warns merchants to await a verified `PAYMENT.CAPTURE.COMPLETED` webhook before fulfillment, yet allows rate-limited polling for missed or delayed events. Check that the capture itself is `COMPLETED`. A browser return is insufficient (lines 31, 137–149, 181–191).

## Integration detail

For Indomaret Orders v2, match capture completion and decline webhooks to `resource.supplementary_data.related_ids.order_id`, but use `resource.id` for `CHECKOUT.ORDER.DECLINED`. After a capture decline, withhold fulfillment and ask the payer to start a new order (December lines 141–149).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/indomaret/orders-v2-api-2026-12-26|December 26, 2026 website snapshot]]
