---
title: "PayPal developer portal · Integrate Verkkopankki using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/verkkopankki/js-sdk"
raw_files:
  - "paypal-new/verkkopankki/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The JavaScript SDK v6 guide covers one-time Verkkopankki payments in EUR for payers in Finland. Onboard sellers before payment. Progressive onboarding is unsupported. Check eligibility before rendering the hosted name field and button. Use `testBuyerCountry` only in sandbox (lines 25–30, 46–74, 86–115).

The merchant must collect email separately and send it in the server-side Orders v2 request, although the browser example omits it. Set `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` for PayPal to capture automatically. In `onApprove`, read the order instead of capturing again (`422`). Show success only when every purchase unit has captures and all are `COMPLETED` (lines 29, 120–142, 175–216).

Approval can occur after checkout closes. Verify webhook signatures server-side and fulfill idempotently on `PAYMENT.CAPTURE.COMPLETED`. Never fulfill declined captures (lines 220–229).

## Integration detail

Validate the hosted field and call `start()` directly from the button click handler with `presentationMode: "popup"` and the `createOrder()` promise. Browsers block pop-ups outside a user action (lines 146–171).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/verkkopankki/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
