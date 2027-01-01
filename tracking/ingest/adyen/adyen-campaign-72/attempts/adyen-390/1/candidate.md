---
title: "Adyen Issuing: Manage card data"
type: source
date_ingested: 2026-10-20
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/manage-card-data"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/issuing/manage-card-data/2026-12-27.md"
  - "adyen/docs/issuing/manage-card-data/2026-09-15.md"
tags: [adyen, issuing, card-data, pan, pin, encryption]
---

## Overview

The Adyen Issuing guide captured on 2026-12-27 describes how a platform can use Adyen’s API to let cardholders view their issued card’s primary account number (PAN) or expiration date and view or change their PIN. Cardholders may need these details to authenticate a payment or ATM withdrawal (lines 17–24).

## Key takeaways

The platform must encrypt all data transferred between its servers and Adyen during these operations. The guide cites AES and ISO PIN block format 4 as examples. Platforms can implement the algorithms themselves or use encryption and decryption methods from Adyen’s iOS and Android SDKs. Secured sessions are optional when using the SDKs (2026-12-27, lines 26–30).

The guide lists secured sessions, Adyen Card Reveal iOS and standard encryption algorithms separately for card details (lines 32–40), PIN reveal (lines 42–50) and PIN change (lines 52–60). It gives no SDK release versions or criteria for confirming a PIN change.

> [!warning] Contradiction
> Conflict with the earlier iOS-only description. On 2026-09-15, the guide described the card-management SDK as available only for iOS and forecast an Android release (lines 28–30). On 2026-12-27, it describes SDK encryption and decryption methods for both iOS and Android and introduces optional secured sessions (lines 28–30). Each operation adds a secured-sessions route alongside the existing Card Reveal iOS and standard-encryption routes (2026-09-15, lines 32–57 and 2026-12-27, lines 32–60). The introduction now says manage instead of reveal, but both captures already cover card-detail reveal and PIN reveal or change. Both require encryption of all transferred data and cite AES and format 4, which December names more precisely as ISO PIN block format 4 (both captures, lines 21–26). The captures do not establish an Android release date or an Android equivalent of every iOS procedure.

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Issuing hub, modified and captured 2026-09-15, routes a platform to guides for letting its cardholders reveal issued-card details such as PAN or expiration date, reveal a PIN, or change a PIN. It concerns cardholder access to sensitive card data, not card creation or payment authorisation. See [[adyen]] and [[adyen-issuing]].

### Key takeaways · 2026-09-15

- The page says these processes transfer sensitive card data between the platform's servers and Adyen, and **all transferred data must be encrypted**, using methods such as AES and ISO format 4. It offers either an implementation of the encryption/decryption algorithms or the Adyen SDK for card management; the linked child guides own the operation-specific payloads and security steps.
- At this snapshot the card-management SDK is described as available **only for iOS apps**. The page says an Android SDK “will be released soon,” which is a dated forecast, not evidence of current Android availability. The child links label the iOS path “Adyen Card Reveal iOS” and separately offer standard-encryption paths.
- This page is a navigation hub. It does not specify SDK release versions, API credentials or roles, ciphertext format per operation, PCI scope, PIN-change completion, or whether a particular card transaction authenticated or succeeded. Follow the relevant child procedure and current product requirements before applying it.

### Detail locators · 2026-09-15

- Pinned raw lines 15–24: cardholder use case and reveal/change options.
- Pinned raw lines 26–30: mandatory encrypted transport, AES/ISO-4 examples, SDK option and iOS-only snapshot.
- Pinned raw lines 32–57: child routes for card details, PIN reveal and PIN change, each with iOS SDK and standard-encryption variants.

### Related · 2026-09-15

- [[adyen-issuing]] — card-program and payment-instrument context.

### Related raw API references · 2026-09-15

- [[raw/adyen/docs/issuing/manage-card-data/reveal-card-details-ios-sdk/2026-09-15|Card details with iOS SDK]]; [[raw/adyen/docs/issuing/manage-card-data/reveal-card-details/2026-09-15|card details with standard encryption]] — navigation only.
- [[raw/adyen/docs/issuing/manage-card-data/reveal-pin-ios-sdk/2026-09-15|PIN reveal with iOS SDK]]; [[raw/adyen/docs/issuing/manage-card-data/reveal-pin/2026-09-15|PIN reveal with standard encryption]] — navigation only.
- [[raw/adyen/docs/issuing/manage-card-data/change-pin-ios-sdk/2026-09-15|PIN change with iOS SDK]]; [[raw/adyen/docs/issuing/manage-card-data/change-pin/2026-09-15|PIN change with standard encryption]] — navigation only.

## Raw Sources

- [[raw/adyen/docs/issuing/manage-card-data/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/issuing/manage-card-data/2026-09-15|Adyen Issuing manage-card-data hub, captured 2026-09-15]]
