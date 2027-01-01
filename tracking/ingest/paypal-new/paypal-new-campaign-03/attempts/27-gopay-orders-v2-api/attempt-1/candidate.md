---
title: "PayPal developer portal · Integrate GoPay using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/gopay/orders-v2-api"
raw_files:
  - "paypal-new/gopay/orders-v2-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The GoPay Orders v2 API guide covers server-side checkout for payers in Indonesia paying in IDR. Onboard sellers before payment, collect the payer’s full name and subscribe to webhooks. Progressive onboarding is unsupported (lines 21–33).

Create the order with `CAPTURE` and `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` for automatic capture. Redirect the payer using the returned `payer-action` link. A return does not confirm payment (lines 37, 83, 112–118, 185).

The guide warns against fulfillment before a verified `PAYMENT.CAPTURE.COMPLETED` webhook and requires idempotent fulfillment (lines 29, 124–130). Yet for missed or delayed webhooks, it permits rate-limited fallback polling and directs merchants to confirm that the capture itself is `COMPLETED` before fulfillment (lines 162–172).

## Integration detail

Match capture completion and decline webhooks to the order using `resource.supplementary_data.related_ids.order_id`. For `CHECKOUT.ORDER.DECLINED`, use `resource.id` instead (line 122).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/gopay/orders-v2-api-2026-12-26|December 26, 2026 website snapshot]]
