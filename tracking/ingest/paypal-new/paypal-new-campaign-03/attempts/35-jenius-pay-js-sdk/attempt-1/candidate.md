---
title: "PayPal developer portal · Integrate Jenius Pay using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/jenius-pay/js-sdk"
raw_files:
  - "paypal-new/jenius-pay/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The JavaScript SDK v6 guide covers PayPal’s Jenius Pay button and one-time popup payments. Request enablement approval and onboard sellers before accepting payments. Progressive onboarding is unsupported. Before rendering, check eligibility for the seller account, buyer country and order currency (lines 22–23, 41–58, 222).

The sample hosts only the buyer’s full name. Collect email and phone separately for server-side Orders v2 creation. Set `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. PayPal completes the order automatically on buyer approval. In `onApprove`, read the order by `data.orderId`. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS` (lines 115–141, 174).

The buyer may close the page before `onApprove` runs. Verify webhook signatures server-side, discard failures and fulfill idempotently on `PAYMENT.CAPTURE.COMPLETED` (lines 208–216, 226).

## Integration detail

Validate the hosted name field, then call `start()` directly in the button’s click handler with popup mode and the `createOrder()` promise. Browsers block popups opened outside a user action (lines 145–170).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/jenius-pay/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
