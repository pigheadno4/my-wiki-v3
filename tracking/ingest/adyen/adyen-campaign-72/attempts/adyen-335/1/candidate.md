---
title: "Adyen Issuing: Install mobile Authentication SDK for OOB"
type: source
date_ingested: 2026-10-19
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/3d-secure/oob-auth-sdk/install-sdk-mobile"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/issuing/3d-secure/oob-auth-sdk/install-sdk-mobile/2026-12-27.md"
  - "adyen/docs/issuing/3d-secure/oob-auth-sdk/install-sdk-mobile/2026-09-15.md"
tags: [adyen, issuing, authentication, 3d-secure, mobile-sdk]
---

## Overview

Adyen’s client-side Authentication SDK lets developers check a cardholder’s device for Strong Customer Authentication (SCA) eligibility, register it for device binding and authenticate online card transactions with 3D Secure. Out-of-band authentication combines possession through device binding with knowledge or inherence according to the device’s access configuration. The guide specifies Adyen for Platforms support and also describes SCA use for Adyen Business Accounts (December 27, lines 19–35).

## Key takeaways

Native Android apps use Kotlin or Java and must target at least API 21 (Android 5.0). Authentication requires API 26 or later (Android 8.0+) and Google Play Services on the cardholder’s device. For API 36 builds, the guide requires Android Gradle Plugin 8.9.1 or later and specifies Android 16.0 or later (lines 39–55).

Native iOS apps require iOS 14+, Xcode 13.2+ and Swift 5.5+. LIVE requires a TestFlight or App Store release build and prohibits Xcode debug builds. Tested support extends through iOS 27.x and Xcode 27.x. Later major versions have no compatibility guarantee (lines 57–66).

The guide shows Android Gradle dependency version 0.2.1 and iOS installation via Swift Package Manager (minimum 1.0.0), Carthage or CocoaPods (lines 68–105). Device registration is a required next step. Device management is covered separately (lines 107–119).

> [!info] Documentation changes
> On 2026-09-15, the guide distinguished the Android app target of API 21+ from the authentication device requirement of API 26+ with Google Play Services (lines 46–50). On 2026-12-27, it retained those thresholds, added Android version mappings and specified Android Gradle Plugin 8.9.1+ for API 36 builds, with support for that case limited to Android 16.0+ (lines 46–55). The iOS minimums and LIVE release-build restriction remain unchanged. December adds tested support through iOS 27.x and Xcode 27.x without guaranteeing later major versions (2026-09-15, lines 52–57 and 2026-12-27, lines 57–66). Installation methods and listed dependency versions remain unchanged (2026-09-15, lines 59–96 and 2026-12-27, lines 68–105).

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen guide (last modified 2023-07-12; captured 2026-09-15) describes installing the **client-side Authentication SDK** for Issuing out-of-band (OOB) cardholder authentication. It uses device binding as the possession factor and knowledge or inherence according to device access configuration. The SDK is described for checking SCA device eligibility, registering a cardholder's device and authenticating online card transactions with 3D Secure; its integration can also serve Adyen Business Accounts SCA. This is issuer/cardholder OOB tooling, distinct from merchant checkout 3DS2 SDK integration.

### Key takeaways · 2026-09-15

- Although the page sits under an Issuing URL, its requirements table says the feature is supported with an **Adyen for Platforms** integration (raw lines 29-35). The page does not establish that an Issuing-only or Business Accounts-only setup qualifies; verify account/product availability with Adyen.
- Native Android uses Kotlin or Java. The app must target Android API level **21+**, but the authentication feature works on devices running **API 26+** and needs **Google Play Services** on the cardholder's device (raw lines 37-50). Meeting the app target alone does not make a device authentication-eligible.
- Native iOS uses Swift; the captured prerequisites are **iOS 14+**, **Xcode 13.2+**, and **Swift 5.5+**. For the LIVE environment, Adyen requires a **TestFlight or App Store release build**, explicitly excluding Xcode debug builds (raw lines 52-57).
- The snapshot shows Gradle dependency `com.adyen.authentication:android-authentication:0.2.1` for Android and iOS package routes through Swift Package Manager (`adyen-authentication-ios`, minimum version `1.0.0`), Carthage, or CocoaPods (`AdyenAuthentication`) (raw lines 59-96). These are captured example/version instructions, not proof of the currently supported SDK release.
- Device registration and management are separate next steps linked at raw lines 98-110; installation alone does not bind a device, complete SCA, authenticate a particular transaction, or authorize/capture a card payment.

### Related · 2026-09-15

- [[adyen]] — provider.
- [[adyen-issuing]] — Issuing concept and source route.
- [[adyen-business-accounts]] — separate Business Accounts product context.

## Raw Sources

- [[raw/adyen/docs/issuing/3d-secure/oob-auth-sdk/install-sdk-mobile/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/issuing/3d-secure/oob-auth-sdk/install-sdk-mobile/2026-09-15|2026-09-15 capture of mobile Authentication SDK installation guide]]
