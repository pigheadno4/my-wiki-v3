---
title: "PayPal developer portal · Integrate Estonia Banks using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/estonia-banks/js-sdk"
raw_files:
  - "paypal-new/estonia-banks/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

For one-time Estonia Banks payments with a PayPal-rendered button, request approval and onboard sellers before accepting payments. Progressive onboarding is unsupported. JavaScript SDK v6 checks seller and buyer eligibility before rendering. Remove `testBuyerCountry` in live (lines 18–23, 41–71, 87–91).

The hosted field collects the buyer’s full name. Your server creates the Orders v2 order with buyer country `EE` and `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. PayPal completes the order automatically on buyer approval. In `onApprove`, read the order using `data.orderId`. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS` (lines 115–119, 141, 174).

The buyer may close the page before `onApprove` runs. Verify webhook signatures on your server, ignore failed verification and fulfill on `PAYMENT.CAPTURE.COMPLETED` (lines 208–216, 226).

## Integration detail

Validate the hosted name field and call `start()` directly from the button’s click handler with popup presentation and the `createOrder()` promise. Browsers block popups opened outside a user action (lines 145–170).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/estonia-banks/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
