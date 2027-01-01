---
title: "PayPal developer portal · Integrate Indonesia Banks using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/indonesia-banks/js-sdk"
raw_files:
  - "paypal-new/indonesia-banks/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The Indonesia Banks JavaScript SDK v6 guide covers one-time IDR payments by payers in Indonesia. Request approval first. Partners must onboard sellers before payment. Check seller and payer eligibility before rendering. The SDK hosts the full-name field. Merchants collect email and phone for server-side Orders v2 creation (lines 25–40, 55–57, 129–136).

With `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, PayPal captures when the payer pays the code through internet banking or at an ATM. In `onApprove`, read the order. Manual capture returns HTTP 422 `ORDER_COMPLETION_IN_PROGRESS`. Approval leaves payment pending. Verify webhook signatures on the server and fulfill only once on `PAYMENT.CAPTURE.COMPLETED`. PayPal cancels and refunds approved orders it fails to capture within the capture window (lines 165, 198, 231–245).

## Integration detail

After validating the hosted field, call `start()` in the same click handler with `presentationMode: "popup"`. Pass the `createOrder()` promise without awaiting it first so the server call doesn't delay the pop-up (lines 169–194).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/indonesia-banks/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
