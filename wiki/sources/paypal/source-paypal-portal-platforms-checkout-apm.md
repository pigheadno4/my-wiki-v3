---
title: "PayPal developer portal · Platforms · Alternative payment methods"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/checkout/apm"
raw_files:
  - "paypal-new/platforms/checkout/apm-2026-12-26.md"
  - "paypal-new/platforms/checkout/apm-2026-07-15.md"
tags: [paypal, apm]
---

## Overview

Select partners can offer alternative payment methods (APMs) through existing JavaScript SDK v5 client-side checkout. Adding funding sources constitutes acceptance of the PayPal Alternative Payment Methods Agreement alongside the applicable country user agreement. Inform payers that PayPal processes payments through a checkout disclosure with a privacy link or a privacy notice shown before payment (lines 25–28, 36–40).

Methods vary by country and appear only for eligible buyers with `style.layout=vertical`, `intent=capture`, `commit=true` and `vault=false`. Delayed capture, subscriptions, vaulting and shipping change callbacks are incompatible (lines 76–100).

After the buyer approves payment through the alternative provider, the buyer returns and the merchant initiates completion. PayPal recommends subscribing to `CHECKOUT.ORDER.APPROVED`. The server handler checks each event against completed transactions in the database. If the buyer authorized payment but exited before finalizing, capture using the event’s order ID (lines 23, 78–83, 172–209).

The sample order is `COMPLETED` while its capture is `PENDING` (lines 236–242, 292). The giropay test example is obsolete. PayPal ended support June 30, 2024 (lines 314–316).

## Changes since July 15, 2026

December lines 5–15 add a JavaScript SDK v5 badge absent from July lines 1–5. December lines 314–316 confirm the giropay sunset that July lines 296–298 described in future tense, while retaining the same obsolete test example.

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/platforms/checkout/apm-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/checkout/apm-2026-07-15|July 15, 2026 comparison snapshot]]
