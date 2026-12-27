---
title: "PayPal developer portal · Android SDK · Troubleshooting"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/android/troubleshooting"
raw_files:
  - "paypal-new/sdk/android/troubleshooting-2026-12-26.md"
tags: [paypal, android-sdk]
---

## Overview

PayPal’s December 26, 2026 troubleshooting guide helps Android developers diagnose and verify fixes for Mobile SDK v3.0.0 integration problems by symptom (lines 6–20).

- Call `createPayPalSession()` before PayPal `start()` or `vault()`. For checkout, start the session on tap before or alongside order creation. For PayPal saving without purchase, the [[source-paypal-portal-sdk-android-add-payment-methods-paypal-checkout|Checkout guide]] directs the app to start the session before the server creates the setup token (Checkout lines 241–258). Check the sandbox or live environment and the required `merchantId`, which differs from the client ID (lines 48–58).
- Configure at least one of `returnAppUrl` or `fallbackSchemeUrl`. PayPal recommends both. For App Links, verify the link and match return and cancel URLs to the registered host and path prefix (lines 64–68).
- `start()` reports only whether checkout launched. Set the return activity to `singleTop` and call `finishStart(intent)` in `onNewIntent` for `Success`, `Canceled`, `Failure` or `NoResult`. Handle `null` separately when this process has no matching `start()` or `vault()` call (lines 70–74).
- Browser fallback is expected if the buyer is ineligible for App Switch, lacks the PayPal app, is outside the US or supplies an identity email that differs from the signed-in PayPal account (lines 76–80).
- For card order approval with 3D Secure, call `presentAuthChallenge()` on `AuthorizationRequired`, then `finishApproveOrder(intent)` in `onNewIntent` on return (lines 92–96). For card vaulting, the [[source-paypal-portal-sdk-android-add-payment-methods-card|card guide]] uses `finishVault(intent)` instead.

## Integration detail

To resume an in-flight card 3D Secure challenge after Android kills the app process, persist `cardClient.instanceState` before process death and call `cardClient.restore(instanceState)` when the activity is recreated (lines 98–106).

## Related

- Company [[paypal]]
- Topic [[paypal-android-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/android/troubleshooting-2026-12-26|December 26, 2026 website snapshot]]
