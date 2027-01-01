---
title: "PayPal developer portal · Integrate Jenius Pay using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/jenius-pay/orders-v2-api"
raw_files:
  - "paypal-new/jenius-pay/orders-v2-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The December 26, 2026 Jenius Pay Orders v2 guide covers custom checkout for buyers in Indonesia. Presentment and processing require IDR. Onboard sellers before accepting payments. Progressive onboarding is unsupported (lines 14–25).

Create the order on your server with `intent` set to `CAPTURE` and `processing_instruction` set to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. Redirect the buyer using the returned `payer-action` URL. Jenius Pay captures automatically on approval. Never call capture separately (lines 22–33, 118–120).

Verify webhook signatures on your server and fulfill idempotently on `PAYMENT.CAPTURE.COMPLETED`. Approval can occur after checkout closes. If events are late or missing, check order details for a `COMPLETED` capture of the expected amount. Order status `COMPLETED` can also indicate a decline (lines 124–132, 164–174).

## Integration detail

Match Jenius Pay capture completion and decline webhooks to the saved Orders v2 order ID using `resource.supplementary_data.related_ids.order_id`. For `CHECKOUT.ORDER.DECLINED`, use `resource.id` instead (lines 72 and 126).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/jenius-pay/orders-v2-api-2026-12-26|December 26, 2026 website snapshot]]
