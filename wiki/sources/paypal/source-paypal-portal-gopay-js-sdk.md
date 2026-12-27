---
title: "PayPal developer portal · Integrate GoPay using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/gopay/js-sdk"
raw_files:
  - "paypal-new/gopay/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

GoPay JavaScript SDK v6 renders a hosted full-name field and button for one-time payments. Onboard sellers before accepting payments. Progressive onboarding is unsupported. Payers must be in Indonesia and orders must use IDR. Before rendering, load `gopay-payments` and check eligibility with `gopay`. Use `testBuyerCountry` only in sandbox (lines 24–36, 51–81).

The server creates an Orders v2 order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` so PayPal captures automatically. In `onApprove`, read the order. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS` (lines 127–149, 182). Approval means pending. Verify webhook signatures on the server and fulfill only once on `PAYMENT.CAPTURE.COMPLETED`. If the capture window expires without capture, PayPal cancels and refunds the order (lines 215–229).

## Integration detail

The GoPay JavaScript SDK v6 troubleshooting table directs the server to include both `name` and `country_code` in `payment_source.gopay` and recreate the order after `400 MISSING_REQUIRED_PARAMETER` (line 238).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/gopay/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
