---
title: "PayPal developer portal · Integrate Latvia Banks using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/latvia-banks/js-sdk"
raw_files:
  - "paypal-new/latvia-banks/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The Latvia Banks JavaScript SDK v6 guide covers one-time payments with buyer approval in a pop-up. Request enablement and have the seller configure their PayPal business account to accept payments and convert them to their default currency. Partners must onboard sellers before payment. Progressive Onboarding is unsupported (lines 22–28). Check seller, buyer country and currency eligibility before rendering. Remove `testBuyerCountry` in live (lines 43–45, 224).

The server creates an Orders v2 order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. PayPal completes it on buyer approval. In `onApprove`, read the order. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS` (lines 121–143, 176). Even a declined payment can have order status `COMPLETED`. Fulfill only after `PAYMENT.CAPTURE.COMPLETED` or confirmed capture status `COMPLETED` (lines 206–218).

## Integration detail

To avoid a blocked pop-up, validate the hosted full name field and call `start()` in the same click handler. Pass the `createOrder()` promise without awaiting it first or inserting other asynchronous calls (lines 147–172, 225–226).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/latvia-banks/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
