---
title: "PayPal developer portal · Integrate Bizum using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/bizum/js-sdk"
raw_files:
  - "paypal-new/bizum/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The Bizum JavaScript SDK v6 guide covers hosted one-time payments in EUR for payers in Spain. Contact your account manager before integration and onboard sellers before accepting payments. Progressive onboarding is unsupported. Check seller and payer eligibility before rendering the name field and button. Use `testBuyerCountry` only in sandbox (lines 24–31, 46–74).

Your server creates an Orders v2 order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` for PayPal to capture automatically. In `onApprove`, read the order instead of capturing again. Show success only when every capture in every purchase unit is `COMPLETED` (lines 120–142, 175–216).

Approval can occur after checkout closes. Verify webhook signatures server-side and fulfill idempotently on `PAYMENT.CAPTURE.COMPLETED`. Never fulfill a declined capture. Notify the payer if PayPal reverses approval, cancels and refunds the order after missing the capture window (lines 220–229).

## Integration detail

For Bizum JavaScript SDK v6, validate the hosted field and call `start()` directly from the button click handler with `presentationMode: "popup"` and the `createOrder()` promise. Browsers block pop-ups opened outside a user action (lines 146–171).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/bizum/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
