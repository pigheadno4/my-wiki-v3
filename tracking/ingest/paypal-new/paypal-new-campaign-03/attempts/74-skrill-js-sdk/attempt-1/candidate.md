---
title: "PayPal developer portal · Integrate Skrill using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/skrill/js-sdk"
raw_files:
  - "paypal-new/skrill/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Skrill one-time payments with JavaScript SDK v6 require approval and prior seller onboarding. Progressive onboarding is unsupported. Check eligibility for the seller account, buyer country and order currency before rendering checkout. Remove `testBuyerCountry` and use a live client ID in production (lines 22–25, 41–70, 219).

Validate the buyer’s hosted full name field and start the popup directly from the button click handler (lines 82–111, 142–167). Your server creates the Orders v2 order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. PayPal completes it automatically. In `onApprove`, read the order using `data.orderId`. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS` (lines 116–138, 171). The buyer may close checkout before the callback runs. Fulfill on `PAYMENT.CAPTURE.COMPLETED`, not buyer approval (lines 205–213, 223).

## Integration detail

If an approved Skrill order is not captured in time, `CHECKOUT.PAYMENT-APPROVAL.REVERSED` signals that PayPal cancels the order and refunds the buyer (December line 211).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/skrill/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
