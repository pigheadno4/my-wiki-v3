---
title: "PayPal developer portal · Integrate Dragonpay using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/dragonpay/orders-v2-api"
raw_files:
  - "paypal-new/dragonpay/orders-v2-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

For custom checkout, request Dragonpay enablement approval. Partners must onboard sellers before they accept payments. Progressive Onboarding is unsupported. Buyers must be in the Philippines, with PHP for presentment and processing (lines 14–24).

Create an Orders v2 order on your server with `CAPTURE` and `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. Redirect the buyer using the returned `payer-action` URL. Dragonpay captures automatically on approval. Skip a separate capture call (lines 24, 35, 122).

Verify webhook signatures server-side and fulfill idempotently on `PAYMENT.CAPTURE.COMPLETED`. For either decline event, offer another payment method. If webhooks are late or missing, check for a `COMPLETED` capture of the expected amount. Order status `COMPLETED` can also mean a decline (lines 128–136, 168–178).

## Integration detail

Match Dragonpay Orders v2 capture webhooks to the saved order ID using `resource.supplementary_data.related_ids.order_id`. For `CHECKOUT.ORDER.DECLINED`, use `resource.id` instead (December lines 75 and 130).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/dragonpay/orders-v2-api-2026-12-26|December 26, 2026 website snapshot]]
