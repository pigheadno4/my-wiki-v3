---
title: "PayPal developer portal · Android SDK · Accept a card payment"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/android/add-payment-methods/card"
raw_files:
  - "paypal-new/sdk/android/add-payment-methods/card-2026-12-26.md"
tags: [paypal, android-sdk]
---

## Overview

The December 26, 2026 Android Mobile SDK v3 guide covers Advanced Credit and Debit Card (ACDC) checkout. Add `card-payments`, initialize `CardClient` with `CoreConfig` and register the 3D Secure return scheme. The merchant app builds and validates the card form and uses `CardRequest` without `createPayPalSession()` (lines 6–28, 58–69).

The merchant server creates an Orders v2 order and returns only its ID. If `approveOrder()` returns `AuthorizationRequired`, the app calls `presentAuthChallenge()`. Success means the challenge launched. Pass the buyer’s return intent to `finishApproveOrder()` in `onNewIntent`. Only after direct approval or successful challenge resolution should the server capture the order to complete payment (lines 71–79, 103–158).

- Android opens the returned `payer-action` challenge URL without the PayPal page validation described for iOS (line 214).
- To save with purchase, set `payment_source.card.attributes.vault` at order creation and retrieve the card token server-side after capture. Without purchase, use `vault()` with a setup token and `finishVault(intent)` after a challenge. The success example passes a setup token ID to `savePaymentToken()` (lines 162–202).
- For production, switch to `LIVE`, use live client and merchant IDs, verify return and result handling, and contact the PayPal account team to enable ACDC (lines 227–233).

## Integration detail

The Kotlin comment describes `SCA.SCA_ALWAYS` as forcing a challenge every time (line 112), while the test table says each approval attempts a challenge (line 223).

## Related

- Company [[paypal]]
- Topic [[paypal-android-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/android/add-payment-methods/card-2026-12-26|December 26, 2026 website snapshot]]
