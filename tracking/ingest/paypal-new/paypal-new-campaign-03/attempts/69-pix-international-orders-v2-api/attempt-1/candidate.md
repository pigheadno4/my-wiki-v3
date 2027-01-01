---
title: "PayPal developer portal · Integrate Pix International using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/pix-international/orders-v2-api"
raw_files:
  - "paypal-new/pix-international/orders-v2-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

For custom checkout, onboard sellers for Pix International before accepting payments. Progressive onboarding is unsupported. Buyers must be in Brazil, and presentment and processing must use BRL. The examples use sandbox credentials (lines 15–26).

Create the Orders v2 order on your server with `intent` set to `CAPTURE`, `processing_instruction` set to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` and `payment_source.pix_international`. Redirect the buyer using the returned `payer-action` URL. Pix International captures automatically on approval. Do not call capture separately (lines 23, 34, 120).

Approval can occur after checkout closes. Match webhooks to the saved order ID. Fulfill on `PAYMENT.CAPTURE.COMPLETED`, never while `PAYER_ACTION_REQUIRED`. For capture or order declines, offer another payment method (lines 73, 126–132, 174, 184).

## Integration detail

If a webhook is late or missing, check order details with `GET /v2/checkout/orders/{id}`. Order status `COMPLETED` indicates payment success. Keep webhooks as the primary signal and observe API rate limits when polling (lines 160–170).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/pix-international/orders-v2-api-2026-12-26|December 26, 2026 website snapshot]]
