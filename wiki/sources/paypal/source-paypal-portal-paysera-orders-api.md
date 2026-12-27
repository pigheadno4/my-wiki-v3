---
title: "PayPal developer portal · Integrate Paysera using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/paysera/orders-api"
raw_files:
  - "paypal-new/paysera/orders-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The Paysera Orders v2 guide covers server-side checkout. The browser JavaScript SDK has a separate guide. Onboard sellers before accepting payments. Progressive onboarding and refunds are unsupported. Use EUR for payers in EE, LV or LT. Obtain sandbox credentials and an access token, and configure a webhook listener (lines 15–25).

Create a `CAPTURE` order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` and `payment_source.paysera`. Redirect the payer using the returned `payer-action` link (lines 33–34, 87 and 117). PayPal captures on approval, which can occur after checkout closes. Ignore the browser return as proof of payment. Verify webhook signatures server-side, match the order and fulfill only once on `PAYMENT.CAPTURE.COMPLETED`. Neither order nor capture declines permit fulfillment (lines 119–131).

## Integration detail

If a webhook is missed or delayed, poll order details only as a fallback within API rate limits. A `COMPLETED` order can contain a declined payment. Check that every purchase unit has captures and every capture is `COMPLETED` (lines 163–171).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/paysera/orders-api-2026-12-26|December 26, 2026 website snapshot]]
