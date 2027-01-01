---
title: "Adyen · Pull provisioning from Apple Wallet"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/tokens-digital-wallet/wallet-provisioning"
raw_files:
  - "adyen/docs/issuing/tokens-digital-wallet/wallet-provisioning/2026-12-27.md"
tags: [adyen, issuing, docs]
---

## Overview

This Adyen Issuing guide explains how to let cardholders start adding an Adyen-issued card from Apple Wallet. It covers the Apple Wallet and Authentication UI extensions, displaying available card passes and provisioning the selected card with the Adyen Apple Pay Provisioning SDK. Pull provisioning must be supported alongside in-app push provisioning for Apple Pay (lines 17–23, 44–54).

## Key takeaways

Use an integration that supports Adyen Issuing and an API credential with the Bank Issuing PaymentInstrument Network Token Activation Data role. Target iOS 13.4 or later, use Xcode 14 or later and Swift 5.7 or later, and install the Adyen Apple Pay Provisioning SDK (lines 25–34).

Add separate Apple Wallet and Authentication UI extension targets. Apple Wallet authenticates the cardholder before provisioning. The authorization provider communicates the authentication result through its completion handler (lines 49–90).

Initialize the SDK at the beginning of each provisioning step. For app availability, pass display and pass request generation, your server calls GET `/paymentInstruments/{id}/networkTokenActivationData` for each relevant payment instrument. Initialize `ExtensionProvisioningService` with the returned `sdkInput` or an array of inputs for multiple instruments (lines 92–102, 112–113, 289–309, 347, 523–543, 581–582, 758–778).

Apple Wallet checks the extension and shows your app if it has cards available to add. Implement `status` using `extensionStatus`. The `requiresAuthentication` flag indicates whether you provide authentication through the UI extension. If initialization fails, return `entriesUnavailableExtensionStatus`. The app has 100 milliseconds to complete the availability steps. If it exceeds that limit, repeat the activation-data GET to refresh `sdkInput` (lines 106–113, 311–330).

Provide card art through the delegate. Use `passEntries` for Wallet on iPhone and `remotePassEntries` for the Watch app on iPhone and Wallet on Apple Watch. The app has 20 seconds to complete the pass-display steps. If it exceeds that limit, repeat the activation-data GET to refresh `sdkInput` (lines 332–347, 545–573).

After the cardholder selects a card, the extension calls the SDK to generate a pass request with a provisioning delegate. The SDK sends the request to the extension. In the `provision(paymentInstrumentId, sdkOutput)` callback, make a POST to `/paymentInstruments/{id}/networkTokenActivationData` with the selected card's payment instrument ID in the path and SDK-generated `sdkOutput` in the body for Adyen to validate. Return the response's `sdkInput` to the SDK. The Apple Wallet extension then provisions the card (lines 575–582, 780–823, 828–837). The guide marks managing network tokens as a required next step (lines 839–845).

> [!info] Scope and limitations
> The 100-millisecond limit applies to reporting app availability and the 20-second limit applies to displaying card passes. Neither establishes an end-to-end provisioning deadline. Generating a pass request precedes the validation exchange and the extension's provisioning of the card (lines 328–330, 571–577, 803–823, 837).

## Related

- [[adyen]] · [[adyen-issuing]]

## Raw Sources

- [[raw/adyen/docs/issuing/tokens-digital-wallet/wallet-provisioning/2026-12-27|December 27, 2026 snapshot]]
