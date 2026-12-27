---
title: "PayPal developer portal · Integrate Kredivo using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/kredivo/orders-v2-api"
raw_files:
  - "paypal-new/kredivo/orders-v2-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The December 26, 2026 Kredivo Orders v2 guide covers server-side checkout for payers in Indonesia using IDR. Onboard sellers before accepting payments. Progressive onboarding and refunds are unsupported (lines 15–26).

Collect the payer’s full name, email and phone. Create a `CAPTURE` order with `payment_source.kredivo` and `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` for automatic capture. Redirect the payer using the returned `payer-action` link (lines 32–36, 92, 128, 201).

The payer may never return. Verify webhook signatures on the server and fulfill only once on `PAYMENT.CAPTURE.COMPLETED`. For a missed or delayed webhook, the guide also describes fallback polling and requires a `COMPLETED` capture before fulfillment. Order status alone is insufficient (lines 28, 134–146, 178–192).

## Integration detail

Match capture completion and decline webhooks to the order using `resource.supplementary_data.related_ids.order_id`. For `CHECKOUT.ORDER.DECLINED`, use `resource.id` and inspect `most_recent_errors`. If capture fails, ask the payer to start a new order (lines 138–146).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/kredivo/orders-v2-api-2026-12-26|December 26, 2026 website snapshot]]
