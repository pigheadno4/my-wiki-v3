---
title: "PayPal developer portal · Integrate Estonia Banks using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/estonia-banks/orders-v2-api"
raw_files:
  - "paypal-new/estonia-banks/orders-v2-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

For custom checkout, onboard sellers for Estonia Banks in advance. Progressive onboarding is unsupported. Buyers must be in Estonia, and presentment and processing must use EUR (lines 19–23).

Create the Orders v2 order on your server with `CAPTURE` and `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. Redirect the buyer using the returned `payer-action` URL. Estonia Banks captures automatically on approval. Do not call capture separately (lines 15, 23, 34, 107).

Verify webhook signatures on your server and match events to the order. Fulfill on `PAYMENT.CAPTURE.COMPLETED`. For late or missing webhooks, check order details and require a `COMPLETED` capture for the expected amount. A `COMPLETED` order can represent a declined payment (lines 113–121, 151–161).

## Integration detail

Match `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DECLINED` to the saved order ID using `resource.supplementary_data.related_ids.order_id`. For `CHECKOUT.ORDER.DECLINED`, use `resource.id` (lines 68 and 115).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/estonia-banks/orders-v2-api-2026-12-26|December 26, 2026 website snapshot]]
