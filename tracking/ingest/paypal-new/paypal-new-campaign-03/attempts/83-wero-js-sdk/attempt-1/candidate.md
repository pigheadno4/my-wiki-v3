---
title: "PayPal developer portal · Integrate Wero using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/wero/js-sdk"
raw_files:
  - "paypal-new/wero/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

For one-time Wero checkout with JavaScript SDK v6, request Wero approval and onboard sellers before accepting payments. Progressive onboarding is unsupported. For live use, switch to a live client ID and remove `testBuyerCountry` (lines 22–23). Check seller, buyer country and currency eligibility before rendering the hosted full name field and button (lines 41–60, 74–111, 219).

Your server creates the Orders v2 order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. PayPal completes it automatically after buyer approval. In `onApprove`, read the order using `data.orderId`. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS` (lines 18, 116–138, 171). The buyer may close checkout before the callback runs. Fulfill on `PAYMENT.CAPTURE.COMPLETED`, not buyer approval (lines 205–213, 223).

## Integration detail

Validate the hosted full name field, then call `start()` directly from the button’s click handler with `presentationMode: "popup"` and the `createOrder()` promise. Browsers block popups opened outside a user action (December lines 142–167, 221).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/wero/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
