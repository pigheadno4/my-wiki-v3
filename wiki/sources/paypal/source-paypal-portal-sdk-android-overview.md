---
title: "PayPal developer portal · Android SDK · Overview"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/android/overview"
raw_files:
  - "paypal-new/sdk/android/overview-2026-12-26.md"
  - "paypal-new/sdk/android-2026-07-15.md"
tags: [paypal, android-sdk]
---

## Overview

PayPal Mobile SDK v3.0.0 handles buyer approval for PayPal, Pay Later, PayPal Credit and card payments in Android apps. Obtain a client ID and merchant ID and enable payment methods on your account through the Developer Dashboard. The app renders payment controls, builds and validates card fields, and registers return links. PayPal decides app-switch eligibility server-side (lines 18–41).

- Render payment controls without an order. When the buyer initiates payment, the merchant server creates the order through Orders v2. For PayPal, prepare the session first. Calling `start()` or `vault()` without `createPayPalSession()` returns a session-not-started error. Cards skip the PayPal session (lines 45–62). The [[source-paypal-portal-sdk-android-add-payment-methods-card|card guide]] clarifies that the app must call `presentAuthChallenge()` on `AuthorizationRequired` and resolve the return with `finishApproveOrder()` for order approval or `finishVault()` for vaulting.
- Match the SDK return and cancel URLs to the app’s registered host and path prefix. After cancellation, return the buyer to checkout. SDK success still requires server-side capture for payment. For the setup-token flow, the overview directs the merchant to store the setup token (lines 38–40, 51–52, 61–63). For saving without purchase, the [[source-paypal-portal-sdk-android-save-without-purchase-cards|card]] and [[source-paypal-portal-sdk-android-save-without-purchase-paypal|wallet]] guides require the server to exchange the approved setup token for a payment token and retain that payment token for future charges.

## Related July 15, 2026 guide

The July guide at `/sdk/android` shows an unversioned PayPal web checkout request passed to `start()` and a listener callback for approval before authorization or capture (July lines 702–718, 764–786). The December overview at the different URL `/sdk/android/overview` specifies v3.0.0 and requires a PayPal session before `start()` or `vault()`, while cards skip that session (December lines 18, 54–60).

## Related

- Company [[paypal]]
- Topic [[paypal-android-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/android/overview-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/sdk/android-2026-07-15|July 15, 2026 related guide, different URL]]
