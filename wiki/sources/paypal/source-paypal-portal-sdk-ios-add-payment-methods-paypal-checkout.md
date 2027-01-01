---
title: "PayPal developer portal · iOS SDK · Accept a PayPal payment"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/ios/add-payment-methods/paypal-checkout"
raw_files:
  - "paypal-new/sdk/ios/add-payment-methods/paypal-checkout-2026-12-26.md"
tags: [paypal, ios-sdk]
---

## Overview

The December 26, 2026 iOS Mobile SDK v3 guide covers PayPal Checkout and saving a buyer’s PayPal account. Add `PayPalPayments` and `PaymentButtons`. On tap, call `createPayPalSession()` before or alongside server-side Orders v2 creation, then pass the order ID to `start()`. Forward the Universal Link to `handleReturnURL()` to receive the buyer’s result. Cancellation is a distinct failure with no charge. After approval, the merchant server captures the order to complete payment (lines 24–30, 62–78, 154–175, 261–265).

- **Save with purchase** requires vault attributes and return and cancel URLs on the order. Line 210 says approval completes the purchase, yet lines 169 and 263 instruct the server to capture. SDK success returns only `orderID` and `payerID`. Retrieve the vaulted token server-side after capture (lines 190–210).
- **Save without purchase** starts a `.vaultWithoutPurchase` session before server setup-token creation and `vault()`. Store `tokenID` and `approvalSessionID` on success. These approval identifiers alone cannot fund another purchase. The [[source-paypal-portal-sdk-ios-install-and-setup|iOS setup guide]] also requires server-side creation of a payment token through Payment Method Tokens v3 before future charges. Pay Later and PayPal Credit support only one-time checkout and saving with purchase. Offers depend on buyer eligibility (lines 214–250, 263).
- **App Switch** requires a US merchant and buyer, eligible integration, matching buyer email and a physical device with the appropriate PayPal app, extended login and biometrics enabled. Identity is optional for session creation. Otherwise checkout falls back to the in-app browser. Contact PayPal’s account team for production enablement (lines 180, 273–280, 301).

## Integration detail

Collect device data before creating the order. The Swift example sends the returned JSON string, rather than a bare ID, to the merchant server for the `PayPal-Client-Metadata-Id` header on the Orders v2 create request (lines 124–131).

## Related

- Company [[paypal]]
- Topic [[paypal-ios-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/ios/add-payment-methods/paypal-checkout-2026-12-26|December 26, 2026 website snapshot]]
