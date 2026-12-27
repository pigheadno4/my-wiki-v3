---
title: "PayPal developer portal · Android SDK · Update Android SDK from v2 to v3"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/android/update-android"
raw_files:
  - "paypal-new/sdk/android/update-android-2026-12-26.md"
tags: [paypal, android-sdk]
---

## Overview

The guide covers migrating an existing PayPal Mobile SDK v2.x Android integration to v3.0.0. Merchants need their encrypted merchant account ID, distinct from the client ID, to initialize `CoreConfig`. The late-v2.x toolchain still applies (lines 44–45, 64–69).

- For PayPal Checkout, replace `paypal-web-payments` with `paypal-payments` and `PayPalWebCheckoutClient` with `PayPalClient`. Call `createPayPalSession()` before `start()` or `vault()` (lines 32–36, 49–56).
- The migration guide directs session-based checkout integrations to pass return and cancel URLs through `ReturnToAppUrlConfig` at session creation and remove them from the server’s Orders v2 create call. Keep the manifest App Link and custom-scheme fallback (lines 35, 116). For saving PayPal with purchase, the [[source-paypal-portal-sdk-android-add-payment-methods-paypal-checkout|v3 Checkout guide]] explicitly requires `payment_source.paypal.experience_context.return_url` and `cancel_url` in the order request. Placeholder values are allowed because the SDK handles the actual return.
- The `start()` callback reports only whether the SDK presented checkout. When the buyer returns, call `finishStart(intent)` in `onNewIntent` for the outcome. The example initiates capture separately on success (lines 37–38, 99–110).
- Card (ACDC) retains its own client and v2.x result-type pattern but also requires `merchantId` (line 40).

## Integration detail

For Pay Later and PayPal Credit, v3 removes the v2 non-session `start()` overload and `PayPalWebCheckoutRequest`. The merchant’s server selects funding through `payment_source.paypal.experience_context.payment_method_selected` when creating the order (lines 120–122).

## Related

- Company [[paypal]]
- Topic [[paypal-android-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/android/update-android-2026-12-26|December 26, 2026 website snapshot]]
