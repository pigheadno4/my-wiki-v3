---
title: "Adyen iOS Mobile POS security guidance"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/mobile-ios/security"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/mobile-ios/security/2026-12-27.md"
  - "adyen/docs/point-of-sale/mobile-ios/security/2026-09-15.md"
tags: [adyen, point-of-sale, mobile-pos, ios, security, pci-mpoc]
---

## Overview

Adyen’s 2026-12-27 iOS Mobile POS guide describes PCI SSC validation of Tap to Pay on iPhone as an MPoC solution for iOS 18.4 and later. Apple also supports earlier versions as approved by Adyen, subject to the same yearly deprecation (lines 25–31).

## Key takeaways

For Tap to Pay, Adyen recommends the latest iOS version available for the device. Update within one year of the installed major, minor or patch release. Only within that window can a communication session be established. Target the latest major release for new solutions (2026-12-27, lines 35–37).

Adyen says the SDK exchanges encrypted payment messages and the mobile device retains no payment details read from cards or wallets. Tap to Pay uses Apple’s Secure Element. The PCI PTS-approved card reader encrypts payment details immediately (lines 43–47).

Integrators must secure secret Adyen API keys on the server, avoid all direct mobile POS app requests to Adyen APIs and set device passcodes (lines 51–55). From iOS Mobile SDK 3.18.0, every PaymentService function requires a passcode. Changing it is allowed. Removing it prevents transactions on that device and irreversibly loses store-and-forward offline payments made while it was set (lines 70–77).

> [!info] Documentation changes
> On 2026-09-15, Adyen said devices needed iOS 18.4 or later for MPoC security benefits and optimal Tap to Pay on iPhone performance (line 35). On 2026-12-27, it recommended the latest iOS version available for the device for those benefits (line 35). The examples changed from iOS 18.4 and 18.4.1, supported until March 31 and April 16, 2026 respectively, to iOS 26.4 and 26.4.1, supported until March 24 and April 8, 2027 respectively (line 29 in each capture). Both retain MPoC validation for iOS 18.4 and later, Apple support for Adyen-approved earlier versions under the same yearly deprecation, and the latest major release target for new solutions (lines 27–37 in both). The 2026-10-14 wiki summary overstated the session rule by saying a communication session only works within a year. Both 2026-09-15 and 2026-12-27 line 36 limit establishing a session and do not specify when an existing session ends. The wiki also reversed the emphasis of the TEST recommendation. Both captures at line 66 advise using only the TEST SDK for internal development and testing. Neither line defines a production configuration. The payment-detail handling, API restrictions and passcode consequences remain unchanged (lines 43–55 and 70–77 in both).

## Related

- [[adyen]] · [[adyen-mobile-pos]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This dated Adyen guide covers security claims and integration practices for iOS Mobile POS, with a Tap to Pay on iPhone MPoC section and shared iOS Mobile SDK guidance that also discusses the card-reader interface. It identifies an irreversible consequence of removing a device passcode from a device holding store-and-forward offline payments. See [[adyen]], [[adyen-mobile-pos]] and [[adyen-api-access]]. The product approval described here is not certification or safety proof for a merchant's particular POS app, network or deployment.

### Key takeaways · 2026-09-15

- Adyen says Tap to Pay on iPhone is PCI SSC validated as an MPoC solution for **iOS 18.4 and later**. The page says Apple continues support on some earlier versions as approved by Adyen, with the same yearly deprecation. In this Tap to Pay section, it says a communication session only works within one year of the release of the specific major, minor or patch iOS version; the cited 18.4 and 18.4.1 dates are examples, not current support dates. It recommends targeting the latest major iOS release for a new Mobile solution.
- Adyen says the Mobile SDK does not keep card or wallet payment details locally, sends and receives encrypted payment messages, and uses code obfuscation and OS/device/app/SDK monitoring and attestation. For **Tap to Pay on iPhone**, it attributes transaction encryption and handling to Apple's Secure Element. For the separate **card-reader** interface, it calls the reader a PCI PTS-approved Secure Card Reader that encrypts payment details immediately. These are Adyen's product claims in the snapshot, not a verified property of a specific integration.
- The page's **must** practices are to keep Adyen API keys secret on the server, never call Adyen APIs directly from the mobile POS app, and set a device passcode. It additionally **recommends** secure POS-app/server communication with mutual authentication such as mTLS to prevent tampering with Terminal API requests; app user login; current SDK, OS and security patches; trusted SDK downloads and integrity checks when possible; and the TEST SDK only for internal development/testing. It warns that older SDK versions stop having transaction requests accepted after a short grace period, without giving a fixed duration.
- The iOS SDK uses Keychain in core operation. From **iOS Mobile SDK 3.18.0**, a passcode is required to call any `PaymentService` function. Changing the passcode is allowed; **removing** it blocks transactions on that device and makes store-and-forward offline payments created while the passcode was set unrecoverable. The page suggests `Never` display lock or a simple staff-rememberable passcode if normal passcode use is inconvenient; it does not remove the passcode requirement.

### Detail locators · 2026-09-15

- `## PCI approval of Tap to Pay on iPhone`: MPoC solution and version-specific iOS release window, including the earlier-version qualification.
- `## Security of the solution`: SDK encryption/no-local-retention and attestation claims; distinct Secure Element and card-reader paths.
- `## Security best practices`: server-held API keys, no direct app-to-Adyen API calls, must versus recommended controls, SDK age and TEST distribution boundaries.
- `### Setting a device passcode`: Keychain dependence, SDK 3.18.0 enforcement, changing versus removing a passcode, and unrecoverable stored offline payments.

### Related · 2026-09-15

- [[adyen-mobile-pos]] — iOS Mobile solution routes and build/management evidence.
- [[adyen-mobile-card-readers]] — physical reader path.
- [[adyen-api-access]] — API credential handling context.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/mobile-ios/security/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/mobile-ios/security/2026-09-15|Adyen Security of the iOS Mobile solutions, captured 2026-09-15]]
