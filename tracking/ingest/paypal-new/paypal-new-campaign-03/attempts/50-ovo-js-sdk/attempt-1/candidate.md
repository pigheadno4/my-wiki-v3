---
title: "PayPal developer portal · Integrate OVO using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/ovo/js-sdk"
raw_files:
  - "paypal-new/ovo/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The OVO JavaScript SDK v6 guide covers one-time IDR payments by payers in Indonesia. Request OVO approval. Partners must onboard sellers before payment. Check eligibility before rendering using `ovo` with the `ovo-payments` component. `testBuyerCountry` is sandbox only (lines 24–39, 54–85).

The hosted field collects only the full name. Collect email and phone separately. Your server creates the Orders v2 order with `payment_source.ovo` and `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` for automatic PayPal capture (lines 128–135, 162–164).

In `onApprove`, read the order without capturing or fulfilling. Approval means pending. Verify webhook signatures server-side and fulfill idempotently only on `PAYMENT.CAPTURE.COMPLETED`. If PayPal misses the capture window, it cancels and refunds the order (lines 197, 230–244).

## Integration detail

After validating the hosted field, call `start()` in the same click handler and pass the `createOrder()` promise without awaiting it first. Other asynchronous calls can delay the pop-up and cause browsers to block it (lines 168–193, 251).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/ovo/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
