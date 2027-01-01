---
title: "PayPal developer portal · Integrate Kredivo using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/kredivo/js-sdk"
raw_files:
  - "paypal-new/kredivo/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The Kredivo JavaScript SDK v6 guide covers one-time popup payments in IDR for payers in Indonesia. Onboard sellers before payment. Progressive onboarding is unsupported. Load `kredivo-payments` and check seller and payer eligibility with `kredivo` before rendering. The hosted field collects only the full name. Collect email and phone separately for `payment_source.kredivo` (lines 24–37, 52–68, 122–125).

Your server creates the Orders v2 order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` for PayPal to capture automatically. In `onApprove`, read the order without capturing or fulfilling it. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS` (lines 129–151, 184–217). Verify webhook signatures on your server. Treat approval as pending and fulfill only once on `PAYMENT.CAPTURE.COMPLETED`. If capture fails, ask the payer to start a new order (lines 221–231).

## Integration detail

Call `start()` directly from the button click handler after validating the hosted field. Browsers block popups opened outside a user action (lines 155–180).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/kredivo/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
