---
title: "PayPal developer portal · Integrate PaysafeCard using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/paysafecard/js-sdk"
raw_files:
  - "paypal-new/paysafecard/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The PaysafeCard JavaScript SDK v6 guide covers one-time payments with a hosted name field, button and approval pop-up. Request enablement, use a supported currency and check seller account and payer country eligibility before rendering. Partners must onboard sellers before payment. Progressive onboarding is unsupported (lines 24–31, 46, 88–118).

Your server creates an Orders v2 order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` so PayPal captures on approval. In `onApprove`, read the order. Capturing again returns `422 ORDER_COMPLETION_IN_PROGRESS`. Show success only when every purchase unit has captures and all are `COMPLETED` (lines 122–144, 177–205).

Payers can approve after closing checkout. Verify webhook signatures server-side and fulfill idempotently on `PAYMENT.CAPTURE.COMPLETED`. Never fulfill declined orders or captures (lines 228–238).

## Integration detail

After validating the hosted field, call `start()` in the same click handler. Pass the `createOrder()` promise without awaiting it first and avoid intervening asynchronous calls so the browser can open the pop-up (lines 148–173).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/paysafecard/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
