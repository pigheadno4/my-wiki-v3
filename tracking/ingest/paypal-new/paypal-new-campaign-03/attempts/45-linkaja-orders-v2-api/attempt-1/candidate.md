---
title: "PayPal developer portal · Integrate LinkAja using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/linkaja/orders-v2-api"
raw_files:
  - "paypal-new/linkaja/orders-v2-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

For custom checkout, request LinkAja approval and use IDR for presentment and processing for buyers in Indonesia. Partners must onboard sellers before payment. Progressive Onboarding is unsupported (lines 17–31).

Create the Orders v2 order on your server with `payment_source.linkaja`, `intent` set to `CAPTURE` and `processing_instruction` set to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. Redirect the buyer using the returned `payer-action` link. PayPal captures automatically on approval. Do not call capture separately (lines 28–39, 124–126).

Approval can occur after checkout closes. Use `PAYMENT.CAPTURE.COMPLETED` to confirm payment and fulfill. If capture or the order is declined, offer another payment method. Never fulfill while `PAYER_ACTION_REQUIRED` persists (lines 130–136, 182–192).

## Integration detail

If a webhook is missing or late, check order details for `COMPLETED`, which indicates successful payment. Observe API rate limits when polling (lines 166–178).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/linkaja/orders-v2-api-2026-12-26|December 26, 2026 website snapshot]]
