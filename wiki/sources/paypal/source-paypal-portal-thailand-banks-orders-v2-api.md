---
title: "PayPal developer portal · Integrate Thailand Banks using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/thailand-banks/orders-v2-api"
raw_files:
  - "paypal-new/thailand-banks/orders-v2-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

For custom checkout, onboard sellers for Thailand Banks before accepting payments. Progressive onboarding is unsupported. Buyers must be in Thailand, with `THB` for presentment and processing (lines 19–22).

Create the Orders v2 order on your server with `CAPTURE`, `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` and `payment_source.thailand_banks`. Redirect the buyer using the returned `payer-action` URL. Thailand Banks captures automatically on approval. Never call capture separately (lines 22, 33, 100–106).

Approval can occur after checkout closes. Verify webhook signatures on your server, ignore failed verification and fulfill idempotently on `PAYMENT.CAPTURE.COMPLETED`. For capture or order declines, offer another payment method (lines 112–120).

## Integration detail

For late or missing webhooks, check order details. Order status `COMPLETED` can also indicate a decline. Fulfill only if `purchase_units[0].payments.captures[0].status` is `COMPLETED` for the expected amount (lines 152–162).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/thailand-banks/orders-v2-api-2026-12-26|December 26, 2026 website snapshot]]
