---
title: "PayPal developer portal · Integrate Floa using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/floa/orders-api"
raw_files:
  - "paypal-new/floa/orders-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The Floa Orders v2 guide covers server-side checkout. Sellers need Floa approval. Partners must onboard sellers before payment. Orders require EUR and payers in Belgium, France, Germany, Italy, the Netherlands, Portugal or Spain (lines 21–29).

Send payer details and installment count in `payment_source.floa_pay` with `CAPTURE` and `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` (lines 33–37, 81–89). Redirect using the returned `payer-action` link. PayPal captures on payer approval, which can occur after checkout closes. Ignore the browser return as proof of payment. Verify webhook signatures server-side and fulfill once on `PAYMENT.CAPTURE.COMPLETED`, never on order or capture decline (lines 126–140).

If a webhook is missed or delayed, you can poll order details as a fallback within API rate limits. Order `COMPLETED` can mean decline. Require a `COMPLETED` capture for the expected amount (lines 172–180).

## Integration detail

Match capture completion and decline webhooks to the order using `resource.supplementary_data.related_ids.order_id`. For `CHECKOUT.ORDER.DECLINED`, use `resource.id` (line 132).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/floa/orders-api-2026-12-26|December 26, 2026 website snapshot]]
