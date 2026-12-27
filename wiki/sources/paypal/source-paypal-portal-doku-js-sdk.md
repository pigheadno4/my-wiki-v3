---
title: "PayPal developer portal · Integrate DOKU using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/doku/js-sdk"
raw_files:
  - "paypal-new/doku/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The JavaScript SDK v6 handles one-time DOKU approval in a pop-up. Request DOKU approval first. Partners must onboard sellers before payment. Progressive Onboarding is unsupported (lines 18–28, 88–93). Before rendering, use `doku-payments` to check eligibility for the seller account, buyer country and order currency. Remove `testBuyerCountry` in live (lines 43–72, 223).

The server creates an Orders v2 order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` so PayPal captures on buyer approval. In `onApprove`, read the order by `data.orderId`. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS` (lines 120–142, 175). The buyer may close checkout before the callback runs. Fulfill on `PAYMENT.CAPTURE.COMPLETED`. If capture times out, PayPal cancels the approved order and refunds the buyer (lines 209–217, 227).

## Integration detail

The hosted DOKU field collects only the buyer’s full name. Collect the required email address and phone number in your own form and send both from the server when creating the order (line 116).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/doku/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
