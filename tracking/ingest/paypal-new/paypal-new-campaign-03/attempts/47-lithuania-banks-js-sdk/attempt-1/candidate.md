---
title: "PayPal developer portal · Integrate Lithuania Banks using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/lithuania-banks/js-sdk"
raw_files:
  - "paypal-new/lithuania-banks/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The Lithuania Banks JavaScript SDK v6 guide covers one-time popup payments. Request approval for `LITHUANIA_BANKS` and onboard sellers before accepting payments. Progressive onboarding is unsupported. Check seller, buyer country and currency eligibility before rendering checkout (lines 23–24, 42–59, 225).

The SDK collects and sends the buyer’s full name. The server creates an Orders v2 order without `payment_source`, using `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` so PayPal completes it automatically. In `onApprove`, read the order by ID. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS` (lines 116–142, 175).

The buyer may close checkout before the callback runs. Verify webhook signatures on the server and fulfill idempotently on `PAYMENT.CAPTURE.COMPLETED`. Buyer approval alone does not establish capture (lines 209–219, 229).

## Integration detail

For Lithuania Banks JavaScript SDK v6, validate the hosted name field and call `start()` directly from the button’s click handler with popup presentation and the `createOrder()` promise. Browsers block popups outside a user action (December 26, lines 146–171).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/lithuania-banks/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
