---
title: "PayPal developer portal · iOS SDK · Install and set up"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/ios/install-and-setup"
raw_files:
  - "paypal-new/sdk/ios/install-and-setup-2026-12-26.md"
tags: [paypal, ios-sdk]
---

## Overview

The December 26, 2026 guide covers one-time setup of PayPal Mobile SDK v3 for iOS. Developers need a PayPal developer account, client ID, merchant ID, Xcode 15+, iOS 16+ and Swift 5.9+. The merchant server must support order creation and capture through Orders v2. The guide broadly calls for server-side setup-token and payment-token creation through Payment Method Tokens v3 (lines 20–27). The [[source-paypal-portal-sdk-ios-add-payment-methods-card|card]] and [[source-paypal-portal-sdk-ios-add-payment-methods-paypal-checkout|PayPal]] guides use that separate setup-token flow for saving without a purchase. For saving with a purchase, they request vaulting on the Orders v2 order and check for the saved token after capture.

Add `FraudProtection` and the relevant payment products through CocoaPods or Swift Package Manager. Reuse one `CoreConfig` across clients and switch from `.sandbox` to `.live` for production (lines 29–61).

For PayPal Checkout, configure Universal Links before testing. Register a custom-scheme fallback and declare the PayPal app scheme for detection. The guide recommends setting the optional `fallbackSchemeURL` because buyers cannot return to checkout if the Universal Link fails without a fallback. Card (ACDC) requires neither Associated Domains nor custom-scheme registration (lines 63–93).

## Integration detail

One Associated Domain can cover both PayPal Checkout return and cancel URLs. Line 65 shows where to host the Apple App Site Association file.

## Related

- Company [[paypal]]
- Topic [[paypal-ios-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/ios/install-and-setup-2026-12-26|December 26, 2026 website snapshot]]
