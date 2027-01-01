---
title: "PayPal developer portal · Integrate Alfamart using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/alfamart/orders-v2-api"
raw_files:
  - "paypal-new/alfamart/orders-v2-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

For merchant-built checkout, the Alfamart Orders v2 guide uses sandbox examples. Sellers must complete Alfamart onboarding upfront. Buyers must be in Indonesia, with presentment and processing in IDR (lines 14–25).

Create the order on your server with `CAPTURE`, `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` and `payment_source.alfamart`. Redirect the buyer using the returned `payer-action` link. The buyer gets a code and pays cash in-store. The Orders guide attributes automatic capture on approval to Alfamart and says to skip a separate capture call (lines 22, 33, 118–120). The [[source-paypal-portal-alfamart|Alfamart overview]] attributes capture to PayPal after the buyer pays in store. Wait for confirmation of successful capture before fulfillment.

Verify webhook signatures on the server and fulfill idempotently on `PAYMENT.CAPTURE.COMPLETED`. Offer another method on order or capture decline. For late or missing events, check order details. Require a `COMPLETED` capture for the expected amount because a `COMPLETED` order can reflect a decline (lines 124–132, 164–174).

## Integration detail

Save the create response’s `id` while the order is `PAYER_ACTION_REQUIRED` and match it to `resource.supplementary_data.related_ids.order_id` in webhook events (lines 72 and 126).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/alfamart/orders-v2-api-2026-12-26|December 26, 2026 website snapshot]]
