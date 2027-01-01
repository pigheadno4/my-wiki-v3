---
title: "PayPal developer portal · iOS SDK · Update iOS SDK from v1 to v2"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/ios/update-ios-v2"
raw_files:
  - "paypal-new/sdk/ios/update-ios-v2-2026-12-26.md"
tags: [paypal, ios-sdk]
---

## Overview

The December 26, 2026 guide helps iOS developers migrate PayPal Mobile SDK v1 integrations to v2.0.0 GA. Check country or territory availability before upgrading. The capture lists no countries. The migration requires no additional platform enrollment or server changes. Existing order creation and capture logic carries forward (lines 16–24, 46–59, 423).

Remove delegate conformance, assignments and methods. Use completion handlers or async/await. `CardClient` retains `approveOrder` and `vault`. `PayPalWebCheckoutClient` renames `approveOrder(request:)` to `start(request:completion:)` (lines 67–80, 209–213). Line 119 describes successful capture, but the card and web checkout examples leave capture or authorization to the merchant server. The card vault example leaves payment token creation to the server (lines 125–130, 172–178, 223–229).

Check `CoreSDKError` failures for card 3D Secure, PayPal checkout or PayPal vault cancellation before generic error handling to avoid misleading buyers (lines 261–295).

The guide reports intermittent async/await crashes with some Xcode 16 beta 5 and later builds paired with early iOS 18 betas. Use completion handlers on affected configurations. For Mac Catalyst apps built with Xcode 16 and running on macOS 14 or earlier, it recommends upgrading to Xcode 16.2 beta or later (lines 379–387, 440).

## Integration detail

Only developers upgrading from 2.0.0 beta to 2.0.0 GA must replace the beta’s two optional completion parameters with a single `Result<T, CoreSDKError>` in every completion block. Async/await signatures remain unchanged (December lines 342–366).

## Related

- Company [[paypal]]
- Topic [[paypal-ios-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/ios/update-ios-v2-2026-12-26|December 26, 2026 website snapshot]]
