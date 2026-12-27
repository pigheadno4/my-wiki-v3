---
title: "PayPal developer portal · iOS SDK · Accept a card payment"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/ios/add-payment-methods/card"
raw_files:
  - "paypal-new/sdk/ios/add-payment-methods/card-2026-12-26.md"
tags: [paypal, ios-sdk]
---

## Overview

The December 26, 2026 guide covers Advanced Credit and Debit Card (ACDC) payments and optional card saving with PayPal Mobile SDK v3 for iOS. Merchants add `CardPayments`, initialize `CardClient` from `CoreConfig`, and build and validate their own card form. Card checkout skips `createPayPalSession()` and requires no return-URL registration (lines 18–24, 49–60).

The merchant server creates an Orders v2 order and returns only its ID to the app. The app calls `approveOrder()` with a `CardRequest`. The SDK resolves any required 3D Secure challenge before completion. After approval, the server must capture the order to complete payment (lines 64–70, 94–130).

- **Save with purchase.** The server sets `payment_source.card.attributes.vault` when creating the order and retrieves the saved card token after capture (lines 133–148).
- **Save without purchase.** The app calls `vault()` with a card and setup token ID. Success returns the setup token ID for storage (lines 150–176). The [[source-paypal-portal-sdk-ios-install-and-setup|iOS setup guide]] also requires server-side creation of a payment token through Payment Method Tokens v3 before future charges.
- **Go live.** Switch to `.live`, use live client and merchant IDs, handle success, challenge cancellation and other failures, and contact the PayPal account team to enable ACDC for production (lines 192–197).

## Integration detail

The December guide reports 3D Secure cancellation as `.failure`. When `CardError.isThreeDSecureCanceled(error)` is true, return the buyer to checkout. PayPal does not charge the buyer (lines 172–177).

## Related

- Company [[paypal]]
- Topic [[paypal-ios-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/ios/add-payment-methods/card-2026-12-26|December 26, 2026 website snapshot]]
