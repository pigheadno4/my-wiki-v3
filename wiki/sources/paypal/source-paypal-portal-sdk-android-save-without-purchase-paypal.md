---
title: "PayPal developer portal · Save PayPal for purchase later with the Android SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/android/save-without-purchase/paypal"
raw_files:
  - "paypal-new/sdk/android/save-without-purchase/paypal-2026-12-26.md"
  - "paypal-new/sdk/android/save-without-purchase/paypal-2026-07-15.md"
tags: [paypal, android-sdk]
---

## Overview

Merchants can save a PayPal Wallet without a purchase and charge later without the payer present or another checkout. The Android guide specifies no SDK version. See lines 26–78 for supported markets.

- Uniquely identify payers, obtain a Developer account and sandbox credentials, enable saving separately for sandbox and live apps, and complete live vetting (lines 87–150).
- The server creates a setup token. The guide’s unversioned `paypal-web-payments` example passes `PayPalWebVaultRequest` to `PayPalWebCheckoutClient.vault()` (lines 162–180, 204–220). For the separate v3 interface see [[paypal-android-sdk#Version 3 Baseline]]. After payer approval, the server exchanges the updated setup token for a payment token. Store it and the PayPal customer ID (lines 204–220, 264–335, 413–422).
- The back-end sample omits required `return_url` and `cancel_url` values (lines 239–258, 358).
- PayPal requires RDA for all customer-initiated transactions using PayPal or Venmo payment tokens. Missing data makes declines likely (lines 152–160).

## Changes since July 15, 2026

July’s instructions named `PayPalVaultRequest` and described `createPayPalSetupToken` as returning a string, while its Kotlin sample used `PayPalWebVaultRequest` and `createVaultSetupToken()` (July lines 183–194, 216). December aligns the instructions with the sample and identifies `setupTokenId` in the helper response (December lines 204–220).

## Related

- Company [[paypal]]
- Topic [[paypal-android-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/android/save-without-purchase/paypal-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/sdk/android/save-without-purchase/paypal-2026-07-15|July 15, 2026 comparison snapshot]]
