---
title: "PayPal developer portal · Integrate Latvia Banks using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/latvia-banks/orders-v2-api"
raw_files:
  - "paypal-new/latvia-banks/orders-v2-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

For merchant-built checkouts, Latvia Banks requires buyers in Latvia and EUR presentment and processing. Request enablement first. Partners must onboard sellers before payment. Progressive Onboarding is unsupported (lines 21–28).

Create the Orders v2 order server-side with `CAPTURE` and `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. Redirect the buyer using the returned `payer-action` link. PayPal captures automatically on approval. Do not call capture separately (lines 28, 39, 112).

Verify webhook signatures server-side and fulfill only once on `PAYMENT.CAPTURE.COMPLETED`. Offer another method on order or capture decline (lines 118–126). For late or missing webhooks, retrieve order details and require capture status `COMPLETED` for the expected amount. Order status `COMPLETED` can also indicate a decline (lines 158–168).

## Integration detail

Match capture completion and decline webhooks to the saved order ID using `resource.supplementary_data.related_ids.order_id`. For `CHECKOUT.ORDER.DECLINED`, use `resource.id` (December line 118).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/latvia-banks/orders-v2-api-2026-12-26|December 26, 2026 website snapshot]]
