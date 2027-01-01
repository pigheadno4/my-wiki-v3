---
title: "PayPal developer portal · Integrate Scalapay using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/scalapay/orders-v2-api"
raw_files:
  - "paypal-new/scalapay/orders-v2-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

For custom checkout, onboard sellers for Scalapay before accepting payments. Progressive onboarding is unsupported. Present and process payments in EUR for buyers in Austria, Belgium, Finland, France, Germany, Italy, the Netherlands, Portugal or Spain (lines 18–21).

Create the Orders v2 order on your server with `CAPTURE`, `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` and `payment_source.scalapay`. Redirect the buyer using the returned `payer-action` URL. Capture is automatic on buyer approval. Never call capture separately (lines 22, 33, 119). The Orders v2 guide attributes capture to Scalapay, while the [[source-paypal-portal-scalapay|Scalapay overview]] attributes it to PayPal.

Buyers can approve after closing checkout. Wait for `PAYMENT.CAPTURE.COMPLETED` before fulfillment. Buyer return alone is insufficient. Offer another payment method on capture or order decline. For late or missing webhooks, check order details for `COMPLETED` and respect polling limits (lines 121–131, 161–173).

## Integration detail

The checkout step mentions collecting the buyer’s full name and country code, but the request table also requires email, phone country calling code and national number (lines 29, 110–114).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/scalapay/orders-v2-api-2026-12-26|December 26, 2026 website snapshot]]
