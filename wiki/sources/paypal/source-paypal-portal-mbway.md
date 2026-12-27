---
title: "PayPal developer portal · Accept MB WAY payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/mbway"
raw_files:
  - "paypal-new/mbway-2026-12-26.md"
  - "paypal-new/mbway-2026-07-15.md"
tags: [paypal, apm]
---

## Overview

The December 26, 2026 beta Orders v2 guide covers Portugal’s MB WAY wallet for online EUR purchases, with refunds within 395 days. Merchants worldwide except in Russia, Japan and Brazil must request enablement for sandbox and live. Partners must onboard merchants before payment acceptance. Billing agreements, multiple seller payments, shipping callbacks, order authorization, chargebacks and buying online to pay in store are unsupported (lines 18–22, 35–53).

Collect the buyer’s full name and MB WAY phone number at checkout. Create a `CAPTURE` order with `payment_source.mbway` and `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` (lines 65–69, 120–130). The overview describes redirection and merchant-initiated completion, but step 3 says the buyer approves in-app without redirection and PayPal captures automatically. The sample response omits the referenced `payer-action` link (lines 28–33, 139–167).

Subscribe to `PAYMENT.CAPTURE.COMPLETED` for success and `PAYMENT.CAPTURE.DENIED` for failure. Step 4 also identifies `CHECKOUT.PAYMENT-APPROVAL.REVERSED` as failure. Setup directs an order lookup after each webhook, while step 4 calls it optional (lines 55–61, 169–176). Match the capture webhook’s order ID to the created order. When using Show order details, respect polling rate limits and check for `COMPLETED` on both the order and capture in the response. Notify the buyer after successful payment (lines 261, 338–342, 439–447).

## Changes since July 15, 2026

December adds a BETA badge and names Orders v2 in the new description (July lines 5–13, December lines 5–22). The live approval link now includes `product=mb_way` and `capabilities=MB_WAY`, which July showed only in the sandbox link (July lines 36–39, December lines 49–52).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/mbway-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/mbway-2026-07-15|July 15, 2026 comparison snapshot]]
