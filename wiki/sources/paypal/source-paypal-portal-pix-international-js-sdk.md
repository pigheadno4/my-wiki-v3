---
title: "PayPal developer portal · Integrate Pix International using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/pix-international/js-sdk"
raw_files:
  - "paypal-new/pix-international/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Pix International one-time payments use JavaScript SDK v6 and Orders v2. Request enablement approval and onboard sellers before accepting payments. Progressive onboarding is unsupported. Check seller, buyer country and currency eligibility before rendering UI. Remove sandbox-only `testBuyerCountry` for live use (lines 23–26, 42–71, 222).

The hosted field collects only the buyer’s full name. Send separately collected email, tax ID and tax ID type to your server despite their omission from the `createOrder` sample (lines 115–139).

The server sets `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` so PayPal completes the order automatically. Read the order in `onApprove`. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS`. The buyer may close the page before the callback runs. Fulfill on `PAYMENT.CAPTURE.COMPLETED` (lines 119–141, 174, 208–216, 226).

## Integration detail

Validate the hosted field, then call `start()` directly from the button’s click handler with popup presentation and the `createOrder()` promise. Browsers block popups opened outside a user action (lines 145–170).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/pix-international/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
