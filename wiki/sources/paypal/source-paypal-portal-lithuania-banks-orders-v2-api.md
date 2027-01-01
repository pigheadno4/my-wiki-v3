---
title: "PayPal developer portal · Integrate Lithuania Banks using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/lithuania-banks/orders-v2-api"
raw_files:
  - "paypal-new/lithuania-banks/orders-v2-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

For custom checkout, onboard sellers for Lithuania Banks in advance. Progressive onboarding is unsupported. Buyers must be in Lithuania, with EUR for presentment and processing (lines 15–23).

Create the Orders v2 order on your server with `intent` set to `CAPTURE` and `processing_instruction` set to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. Redirect the buyer using the returned `payer-action` URL. Lithuania Banks captures automatically on approval. Don't call capture separately (lines 23, 34, 112–114).

Verify webhook signatures on your server and fulfill once on `PAYMENT.CAPTURE.COMPLETED`. For missing or late events, check order details for a `COMPLETED` capture of the expected amount. Order status `COMPLETED` alone can indicate a decline (lines 118–126, 156–166).

## Integration detail

Match `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DECLINED` to the saved order ID using `resource.supplementary_data.related_ids.order_id`. For `CHECKOUT.ORDER.DECLINED`, use `resource.id` (lines 72, 118).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/lithuania-banks/orders-v2-api-2026-12-26|December 26, 2026 website snapshot]]
