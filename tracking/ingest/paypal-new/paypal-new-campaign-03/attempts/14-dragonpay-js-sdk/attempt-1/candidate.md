---
title: "PayPal developer portal · Integrate Dragonpay using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/dragonpay/js-sdk"
raw_files:
  - "paypal-new/dragonpay/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Dragonpay JavaScript SDK v6 supports one-time pop-up payments for Philippine buyers in PHP. Request Dragonpay approval. Partners must onboard sellers before payment. Progressive Onboarding is unsupported. Check seller and buyer eligibility before rendering checkout (lines 22–29, 45–65). Collect the required full name and email in hosted fields and the phone number separately (lines 79–90).

The server creates an Orders v2 base order without `payment_source`. Only checkout without the SDK uses `payment_source.dragonpay`. With `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, PayPal completes the order automatically. Read it in `onApprove`. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS` (lines 130–158, 199).

Buyers can close checkout before `onApprove` runs. Verify webhook signatures on the server, ignore failed verification and fulfill idempotently on `PAYMENT.CAPTURE.COMPLETED`, not buyer approval (lines 233–241, 251).

## Integration detail

After validation, call `start()` in the same click handler and pass the `createOrder(phoneData)` promise without awaiting it. Other asynchronous calls can delay the pop-up and cause the browser to block it (lines 195, 248).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/dragonpay/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
