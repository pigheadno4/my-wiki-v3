---
title: "PayPal developer portal · iOS SDK · Add and customize PayPal, Pay Later, and PayPal Credit buttons"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/ios/add-payment-methods/payment-buttons"
raw_files:
  - "paypal-new/sdk/ios/add-payment-methods/payment-buttons-2026-12-26.md"
tags: [paypal, ios-sdk]
---

## Overview

The December 26, 2026 guide shows iOS developers how to add and customize PayPal, Pay Later and PayPal Credit buttons from the `PaymentButtons` product in PayPal Mobile SDK v3.0.0. Complete SDK installation and setup first (lines 6–8 and 18–20). The button renders without an order or session. The app starts checkout when the buyer taps it, using a SwiftUI trailing closure or a UIKit action registered with `addTarget` (lines 24–39 and 60–68). Rendering a button does not establish Pay Later or PayPal Credit eligibility. Lines 43–58 list `PayPalButton` initializer options, defaults and brand guidance.

## Integration detail

The button combines its label text and wordmark for VoiceOver. Developers should ensure sufficient background contrast and a large enough touch target (December line 72).

## Related

- Company [[paypal]]
- Topic [[paypal-ios-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/ios/add-payment-methods/payment-buttons-2026-12-26|December 26, 2026 website snapshot]]
