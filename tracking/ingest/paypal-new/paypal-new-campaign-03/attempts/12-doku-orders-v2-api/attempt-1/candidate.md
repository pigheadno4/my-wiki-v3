---
title: "PayPal developer portal · Integrate DOKU using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/doku/orders-v2-api"
raw_files:
  - "paypal-new/doku/orders-v2-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The DOKU Orders v2 API guide covers custom checkout for buyers in Indonesia, with IDR required for presentment and processing. Request DOKU enablement. Partners must onboard sellers before accepting payments. Progressive Onboarding is unsupported (lines 18–24).

Create the order on your server with `intent` set to `CAPTURE`, `payment_source.doku` and `processing_instruction` set to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. PayPal captures automatically on buyer approval. Do not call capture separately (lines 25–26, 36).

Redirect using the returned `payer-action` URL. Buyers can approve after closing checkout. Fulfill on `PAYMENT.CAPTURE.COMPLETED`, never while `PAYER_ACTION_REQUIRED`. For capture or order declines, notify the buyer and offer another payment method (lines 121–133, 177, 187).

## Integration detail

If a webhook is missing or late, retrieve the order details and check for `COMPLETED`. Keep webhooks as the primary signal and observe API rate limits when polling (lines 161–173).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/doku/orders-v2-api-2026-12-26|December 26, 2026 website snapshot]]
