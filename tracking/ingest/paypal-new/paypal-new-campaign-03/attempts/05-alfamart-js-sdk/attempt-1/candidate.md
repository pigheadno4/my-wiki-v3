---
title: "PayPal developer portal · Integrate Alfamart using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/alfamart/js-sdk"
raw_files:
  - "paypal-new/alfamart/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

For PayPal’s Alfamart button, sellers must request approval and enable currency conversion. Partners must onboard sellers before payment. Progressive Onboarding is unsupported (lines 22–28). JavaScript SDK v6 checks eligibility before rendering. Seller account, buyer country and currency matter. `testBuyerCountry` is sandbox-only (lines 43–73, 224).

Validate the hosted name field and start the pop-up from the click handler. The server creates an Orders v2 order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. In `onApprove`, read the order. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS` (lines 121–176).

Even a declined payment can leave the order `COMPLETED`. Fulfill idempotently only after server verification of `PAYMENT.CAPTURE.COMPLETED` or confirmation that capture status is `COMPLETED` (lines 206–218).

## Integration detail

The Alfamart JavaScript SDK v6 sample hosts only the buyer’s full name. Collect the required email and phone number separately and send both from the server when creating the Orders v2 order (line 117).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/alfamart/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
