---
title: "PayPal developer portal · Integrate Skrill using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/skrill/orders-v2-api"
raw_files:
  - "paypal-new/skrill/orders-v2-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

For custom checkout, onboard sellers for Skrill before accepting payments. Progressive onboarding is unsupported. Presentment and processing are limited to EUR, GBP and USD. The sandbox examples require an access token (lines 14–24).

Create the Orders v2 order on your server with `CAPTURE`, `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, the buyer’s country code and the account holder’s full name. Redirect the buyer using the returned `payer-action` URL (lines 28–32, 95–107). Skrill captures automatically on approval. Don’t call capture separately.

The buyer can approve after closing checkout. Match webhooks to the order ID. Fulfill on `PAYMENT.CAPTURE.COMPLETED`. For a capture or order decline, notify the buyer and offer another payment method (lines 109–117, 159).

## Integration detail

If a webhook is late or missing, retrieve order details and check for `COMPLETED`. Respect API rate limits when polling. Don’t fulfill while the order remains `PAYER_ACTION_REQUIRED` (lines 145–155, 169).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/skrill/orders-v2-api-2026-12-26|December 26, 2026 website snapshot]]
