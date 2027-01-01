---
title: "PayPal developer portal · Integrate BLIK using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/blik/js-sdk"
raw_files:
  - "paypal-new/blik/js-sdk-2026-12-26.md"
  - "paypal-new/sdk/blik-2026-07-15.md"
tags: [paypal, apm]
---

## Overview

The BLIK JavaScript SDK v6 guide covers one-time PLN payments for payers in Poland. Onboard sellers before accepting payments. Progressive onboarding is unsupported. Check eligibility before rendering the hosted full-name field and button. Remove `testBuyerCountry` before going live (lines 24–28, 43–71, 83–112).

The server creates an Orders v2 order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. PayPal captures on payer approval in the pop-up. In `onApprove`, read the order and check every capture in every purchase unit for `COMPLETED` before showing success. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS` (lines 117–139, 143–168, 172–194).

Approval can follow checkout closure. Verify webhook signatures server-side and fulfill idempotently only on `PAYMENT.CAPTURE.COMPLETED`. Never fulfill on `PAYMENT.CAPTURE.DECLINED`. Notify the payer of cancellation and refund after a capture-window reversal (lines 217–226).

## Related July 15, 2026 guide

The guides use different URLs. July’s `/sdk/blik` example calls capture in `onApprove` (July lines 316–326), while December’s `/blik/js-sdk` configures automatic capture and reads the order in `onApprove` (December lines 117–139, 172–179).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/blik/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/sdk/blik-2026-07-15|July 15, 2026 related guide, different URL]]
