---
title: "PayPal developer portal · Integrate Paysera using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/paysera/js-sdk"
raw_files:
  - "paypal-new/paysera/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

PayPal’s JavaScript SDK v6 renders hosted fields and a button for one-time Paysera payments in EUR. Onboard sellers before accepting payments. Progressive onboarding is unsupported. Check seller and payer eligibility before rendering. Payers must be in Estonia, Latvia or Lithuania. Remove sandbox-only `testBuyerCountry` before going live (lines 24–28, 44–72).

The server creates an Orders v2 order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. PayPal captures on payer approval. In `onApprove`, read the order. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS`. Show success only if purchase units exist, each has captures and all captures are `COMPLETED` (lines 126–148, 181–204).

Approval can occur after checkout closes. Verify webhook signatures server-side and fulfill idempotently on `PAYMENT.CAPTURE.COMPLETED`. Never fulfill declined orders or captures (lines 224–234).

## Integration detail

The SDK submits the payer’s full name and email from hosted fields when `start()` runs. Omit both from the server’s create-order request (line 122).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/paysera/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
