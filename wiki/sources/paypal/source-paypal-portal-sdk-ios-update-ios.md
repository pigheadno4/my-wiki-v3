---
title: "PayPal developer portal · iOS SDK · Update iOS SDK from v2 to v3"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/ios/update-ios"
raw_files:
  - "paypal-new/sdk/ios/update-ios-2026-12-26.md"
tags: [paypal, ios-sdk]
---

## Overview

PayPal’s guide helps merchants migrate their iOS SDK v2 integration to v3.0.0. For PayPal Checkout, replace `PayPalWebCheckoutClient` in `PayPalWebPayments` with `PayPalClient` in `PayPalPayments`. Add the merchant account ID, distinct from the client ID, to `CoreConfig`. The December guide calls Xcode 15+, iOS 16+ and Swift 5.9+ unchanged (lines 29–45, 64–71). Versioned evidence in [[paypal-ios-sdk]] records iOS 14+ at `2.0.1` and `3.0.0`, rising to iOS 16+ at `3.1.0`. The later changelog marks `3.0.0` unsupported and directs users to `3.1.0`.

- Pass `PayPalURLConfig` to `createPayPalSession()` before `start(orderID:completion:)`. The example obtains the order ID from the merchant server and calls for capture after checkout success. Cancellation returns `.failure`. Use `PayPalError.isCheckoutCanceled(error)` to distinguish it from other errors (lines 33–37, 78–98).
- V3 App Switch requires Universal Links, an Associated Domains entitlement and an AASA file. Forward the return through `handleReturnURL(url)`. PayPal recommends registering the optional `fallbackSchemeURL` as backup. The SDK still handles `sdk.ios.paypal` internally for Card 3D Secure and PayPal Checkout’s in-app-browser fallback. Do not register or handle it yourself (lines 44, 101–112).

## Integration detail

Card (ACDC) retains its own client and inherits the `CoreConfig` merchant ID requirement. Its `approveOrder()` still resolves 3D Secure inline on iOS (December line 39).

## Related

- Company [[paypal]]
- Topic [[paypal-ios-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/ios/update-ios-2026-12-26|December 26, 2026 website snapshot]]
