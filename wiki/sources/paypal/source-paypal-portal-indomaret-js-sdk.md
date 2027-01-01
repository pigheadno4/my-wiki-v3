---
title: "PayPal developer portal · Integrate Indomaret using the JavaScript SDK v6"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/indomaret/js-sdk"
raw_files:
  - "paypal-new/indomaret/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Indomaret JavaScript SDK v6 renders a hosted name field and button for one-time cash payments. Request enablement approval. Partners must onboard sellers before payment. Use IDR for payers in Indonesia and check eligibility before rendering. `testBuyerCountry` is sandbox-only (lines 25–32, 55–57, 90–105).

Collect email and phone yourself. Your server creates the Orders v2 order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` so PayPal captures when the payer pays in store. In `onApprove`, read the order. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS` (lines 132–136, 165, 198).

Approval leaves payment pending. Verify webhook signatures on your server and fulfill only once on `PAYMENT.CAPTURE.COMPLETED`. If capture fails, ask the payer to start a new order (lines 231–245).

## Integration detail

Indomaret uses `indomaret-payments` for the SDK component and `indomaret` for the eligibility key and Orders v2 payment source. The names are not interchangeable (lines 35–40).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/indomaret/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
