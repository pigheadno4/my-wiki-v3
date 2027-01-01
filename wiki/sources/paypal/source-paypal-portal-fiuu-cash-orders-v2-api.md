---
title: "PayPal developer portal · Integrate Fiuu Cash using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/fiuu-cash/orders-v2-api"
raw_files:
  - "paypal-new/fiuu-cash/orders-v2-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

For custom checkout, request Fiuu Cash approval. Partners must onboard sellers before payment. Progressive Onboarding is unsupported. Buyers must be in Malaysia, with MYR for presentment and processing. Samples use a sandbox access token (lines 15–28).

Create an Orders v2 order server-side with the buyer’s full name, `MY`, `CAPTURE` intent and `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. Redirect using the returned `payer-action` link. PayPal captures automatically on approval. Don’t call capture separately (lines 25–36, 96–105).

Approval can come after checkout closes. Verify webhook signatures server-side, ignore invalid events and fulfill once on `PAYMENT.CAPTURE.COMPLETED`. Offer another method on order or capture decline. For late or missing webhooks, check for a completed capture of the expected amount. Order `COMPLETED` can mean decline (lines 111–119, 151–161).

## Integration detail

Match Fiuu Cash Orders v2 capture completion and decline webhooks to the saved order ID using `resource.supplementary_data.related_ids.order_id`. For `CHECKOUT.ORDER.DECLINED`, use `resource.id` (lines 69, 113).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/fiuu-cash/orders-v2-api-2026-12-26|December 26, 2026 website snapshot]]
