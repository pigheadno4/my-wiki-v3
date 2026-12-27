---
title: "PayPal developer portal · Android SDK · Update Android SDK from v1 to v2"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/android/update-android-v2"
raw_files:
  - "paypal-new/sdk/android/update-android-v2-2026-12-26.md"
tags: [paypal, android-sdk]
---

## Overview

Merchants upgrading the PayPal Android SDK from v1 to v2 should check country availability first. The capture lists no markets. The migration requires no server changes or additional platform enrollment (lines 16–24).

- Replace v1 listeners with sealed results and pass `Context` to both client constructors. Despite the statement that only callbacks change, v2 also changes call signatures and removes `removeObservers()` (lines 53–93, 135).
- For card approval and vaulting, handle `Success`, `Failure` and `AuthorizationRequired`. The app must present required 3D Secure challenges. In v1, `approveOrder()` launched them automatically, while the vault example checked manually (lines 157–225).
- The migration guide directs developers to pass an `Activity` and callback to web `start()` and `vault()`. The [[paypal-android-sdk#Web Payments|2.3.0 baseline]] also records a deprecated synchronous `start()` overload and two-argument `vault()` presentation. Check the exact v2 release for signatures. Launch success only confirms the tab opened. Retrieve the outcome through `finishStart()` or `finishVault()` (lines 328–401).
- Dispatch redirects from both `onResume()` and `onNewIntent()` to the applicable client’s finish methods. Reassigning the intent alone loses completions. Handle cancellation and treat `NoResult` as a no-op. The card example associates unrelated intents with `NoResult`, while the troubleshooting table says the methods return `null` (lines 229–281, 399, 465–470).
- After successful approval, the server captures or authorizes the order. Vault success leads to server-side payment token creation (lines 161–169, 199–208, 363–385).

## Integration detail

PayPal discontinued the underlying Native Checkout dependency without a replacement. If the app uses `PayPalNativeClient`, migrate to `PayPalWebCheckoutClient` and remove `PayPalNativePayments` from `build.gradle` before upgrading. Keeping the module alongside v2 artifacts causes a build failure (lines 405–417).

## Related

- Company [[paypal]]
- Topic [[paypal-android-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/android/update-android-v2-2026-12-26|December 26, 2026 website snapshot]]
