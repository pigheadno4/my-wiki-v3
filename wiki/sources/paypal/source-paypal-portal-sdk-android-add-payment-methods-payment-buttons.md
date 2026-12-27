---
title: "PayPal developer portal · Android SDK · Add and customize PayPal, Pay Later, and PayPal Credit buttons"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/android/add-payment-methods/payment-buttons"
raw_files:
  - "paypal-new/sdk/android/add-payment-methods/payment-buttons-2026-12-26.md"
tags: [paypal, android-sdk]
---

## Overview

After completing installation and setup, Android developers can use the Mobile SDK v3 `payment-buttons` module to add branded PayPal, Pay Later, and PayPal Credit buttons (lines 11–20). A button renders without an order or session. The guide shows how to create `PayPalButton` in XML or code (lines 24–33). Its click listener example calls `beginCheckout()` to prepare the session, create the order, and call `start()` (lines 60–68).

- See lines 37–58 for customization options, defaults, and the distinct PayPal Credit color enum.
- `PayPalButton` and `PayPalCreditButton` set their own screen reader descriptions. Developers using `PayLaterButton` must supply `android:contentDescription`. The module ships English strings only (line 72).

## Integration detail

For `PayPalButton`, developers can set `customCornerRadius` in code only and cannot combine it with `shape` (lines 37–45).

## Related

- Company [[paypal]]
- Topic [[paypal-android-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/android/add-payment-methods/payment-buttons-2026-12-26|December 26, 2026 website snapshot]]
