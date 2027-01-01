---
title: "Adyen · In-app push provisioning for Apple Pay and Google Pay"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/tokens-digital-wallet/in-app-push-provisioning"
raw_files:
  - "adyen/docs/issuing/tokens-digital-wallet/in-app-push-provisioning/2026-12-27.md"
tags: [adyen, issuing, docs]
---

## Overview

The December 27, 2026 Adyen Issuing guide explains how to integrate in-app push provisioning for Apple Pay on iOS and Google Pay on Android. Cardholders select a button in your app to add an Adyen-issued card to their digital wallet without manually entering card details. Apple Pay also requires a separate pull provisioning integration that starts in Apple Wallet (lines 17–25, 42–49, 1107–1113).

## Key takeaways

You need an integration that supports Adyen Issuing and an API credential with the Bank Issuing PaymentInstrument Network Token Activation Data role. Install the Adyen Apple Pay Provisioning SDK for iOS or the Adyen Google Wallet Provisioning SDK for Android. Target iOS 13.4 or later with Xcode 14 or later and Swift 5.7 or later. Android requires `minSdk` 26 or later and `compileSdk` 35 or later (lines 27–38).

Your backend calls GET `/paymentInstruments/{id}/networkTokenActivationData` with the payment instrument ID in the path, checks for `sdkInput` and returns it to your app. On iOS, initialize `ProvisioningService` with that input. On Android, pass it and an `activityProvider` to `CardProvisioning.create()` and handle creation success or failure (lines 57–73, 239–255, 431–460).

Check the card before starting provisioning. On iOS, call `ProvisioningService.canAddCardDetails()` and include `WatchAvailability` if checking Apple Watch too. Show the Add card to Apple Wallet button when `canAddCard` is true. False means the card is already provisioned on all applicable devices. If true conflicts with an already provisioned card, the guide attributes this to incomplete card scheme configuration and directs you to your Adyen contact (lines 462–498).

On Android, call `cardProvisioning.canProvision()`. Show the Add to Google Wallet button for `CanBeProvisioned` and hide it for `CannotBeProvisioned.AlreadyExistsInWallet`. Other `CannotBeProvisioned` subtypes indicate errors during the check. Contact Adyen if the error persists (lines 500–528).

When the cardholder selects the wallet button, use the provisioning instance to start the flow. On iOS, call `ProvisioningService.start()` with the delegate and presenting view controller. Follow Apple Pay's in-app provisioning guidelines. The delegate accepts the SDK's `sdkOutput` and asks your backend for network token data (lines 530–572). On Android, call `CardProvisioning.provision()` with the cardholder's display name, address and Opaque Payment Card (OPC) provider. The guide directs your app to supply the address and says Google Wallet prompts the cardholder if it is empty. The provider accepts `paymentInstrumentId` and the SDK's `sdkOutput` (lines 799–839).

For either flow, your backend calls POST `/paymentInstruments/{id}/networkTokenActivationData` with `sdkOutput` in the body. Check for the response `sdkInput` and return it to the SDK. It contains encrypted network token data on iOS and the OPC data block on Android (lines 568–586, 795–797, 835–853, 1062–1064).

On iOS, the SDK calls `didFinishProvisioning`. Handle the payment pass or failure information and update the UI to reflect the result. The guide specifies Added to Apple Wallet or Available in Apple Wallet for the provisioned card. On Android, handle the `ProvisionResult` returned when `provision()` finishes and show the card as added on `ProvisionResult.Success` (lines 1066–1105). The guide also marks network token management as a required next step for cards added to digital wallets (lines 1115–1119).

> [!info] Scope and limitations
> The December 27 guide distinguishes eligibility from completion. A positive SDK check allows the app to offer provisioning. The final result comes through `didFinishProvisioning` on iOS or `ProvisionResult` on Android. The TEST API examples do not establish that a particular card was added to a live wallet (lines 70–73, 494–518, 530–536, 846–853, 1066–1105).

## Related

- [[adyen]] · [[adyen-issuing]]

## Raw Sources

- [[raw/adyen/docs/issuing/tokens-digital-wallet/in-app-push-provisioning/2026-12-27|December 27, 2026 snapshot]]
