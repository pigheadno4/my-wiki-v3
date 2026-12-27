---
title: "PayPal developer portal · Integrate Wero using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/wero/orders-v2-api"
raw_files:
  - "paypal-new/wero/orders-v2-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

For custom checkout, onboard sellers for Wero before accepting payments. Progressive onboarding is unsupported. Presentment and processing require EUR. Buyers must be in Belgium, France, Germany, Luxembourg or the Netherlands (lines 18–23).

Create the Orders v2 order on your server with `intent` set to `CAPTURE`, `processing_instruction` set to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` and `payment_source.wero`. Redirect the buyer using the returned `payer-action` URL. Wero captures automatically on approval. Never call capture separately (lines 22, 33, 106).

Buyers can approve after closing checkout. Use webhooks for final status. Fulfill on `PAYMENT.CAPTURE.COMPLETED`. For capture or order declines, notify the buyer and offer another payment method. Never fulfill while `PAYER_ACTION_REQUIRED` (lines 112–118, 160, 170).

## Integration detail

If a webhook is late or missing, check order details and respect API rate limits when polling. An order status of `COMPLETED` indicates payment success (December lines 148–156).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/wero/orders-v2-api-2026-12-26|December 26, 2026 website snapshot]]
