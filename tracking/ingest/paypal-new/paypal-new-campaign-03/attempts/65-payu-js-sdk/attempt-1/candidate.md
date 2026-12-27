---
title: "PayPal developer portal · Integrate PayU using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/payu/js-sdk"
raw_files:
  - "paypal-new/payu/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The PayU JavaScript SDK v6 guide covers one-time payments in PLN or CZK for payers in Poland or Czechia. Onboard sellers before accepting payments. Progressive onboarding is unsupported. Check seller and payer eligibility before rendering the hosted name field and button. Use `testBuyerCountry` only in sandbox (lines 24–28, 43–71, 83–112).

The server creates an Orders v2 order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` so PayPal captures on approval. In `onApprove`, read the order. Manual capture returns HTTP 422 `ORDER_COMPLETION_IN_PROGRESS`. Show success only when every purchase unit has captures and all are `COMPLETED` (lines 117–139, 172–195).

Approval can occur after checkout closes. Verify webhook signatures server-side and fulfill idempotently on `PAYMENT.CAPTURE.COMPLETED`. Never fulfill a declined capture (lines 217–226).

## Integration detail

Validate the hosted field, then call `start()` directly from the button click handler with `presentationMode: "popup"` and the `createOrder()` promise. Browsers block pop-ups opened outside a user action (lines 143–168).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/payu/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
