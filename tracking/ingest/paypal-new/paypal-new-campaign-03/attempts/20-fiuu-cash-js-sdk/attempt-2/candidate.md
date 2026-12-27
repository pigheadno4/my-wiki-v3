---
title: "PayPal developer portal · Integrate Fiuu Cash using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/fiuu-cash/js-sdk"
raw_files:
  - "paypal-new/fiuu-cash/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Fiuu Cash JavaScript SDK v6 supports one-time pop-up payments for buyers in Malaysia using MYR. Request enablement approval. Partners must onboard sellers before payment. Progressive Onboarding is unsupported. Sellers must configure their PayPal business accounts to accept payments and convert them to their default currency (lines 22–28).

Check seller account and buyer country eligibility before rendering. The server creates an Orders v2 order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. PayPal completes it automatically on buyer approval. In `onApprove`, read the order. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS` (lines 44–46, 122–144, 177).

Order status `COMPLETED` can include declines. Fulfill idempotently only after verifying the `PAYMENT.CAPTURE.COMPLETED` webhook signature on the server or confirming capture status `COMPLETED` (lines 207–219).

## Integration detail

After validating the hosted full name field, call `start()` in the same click handler and pass the `createOrder()` promise without awaiting it. Other asynchronous calls can delay the pop-up and cause the browser to block it (lines 148–173, 226–227).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/fiuu-cash/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
