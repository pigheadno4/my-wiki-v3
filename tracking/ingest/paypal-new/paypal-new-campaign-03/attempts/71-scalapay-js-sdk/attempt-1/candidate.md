---
title: "PayPal developer portal · Integrate Scalapay using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/scalapay/js-sdk"
raw_files:
  - "paypal-new/scalapay/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

For Scalapay one-time payments with JavaScript SDK v6, request Scalapay approval and onboard sellers before accepting payments. Progressive onboarding is unsupported. Check seller, buyer country and currency eligibility before rendering checkout. `FR` and `EUR` are sandbox examples. Use a live client ID and remove `testBuyerCountry` for live payments (lines 22–25, 41–70, 221).

Validate the hosted name field and start the popup directly from the button click handler. Your server creates the Orders v2 order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. PayPal completes it on buyer approval. In `onApprove`, read the order by `data.orderId`. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS` (lines 18, 118–173).

The buyer can close checkout before `onApprove` runs. Fulfill only on `PAYMENT.CAPTURE.COMPLETED`. If capture times out, PayPal cancels the order and refunds the buyer (lines 207–215, 225).

## Integration detail

The hosted field collects only the buyer’s full name. Collect email, phone country code and phone number separately and send them to your server for order creation (line 114). The sample `createOrder()` request body shows only currency and processing instruction (lines 121–129).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/scalapay/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
