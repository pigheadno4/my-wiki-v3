---
title: "Adyen Business Accounts: install the Authentication SDK"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/business-accounts/install-auth-sdk"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/business-accounts/install-auth-sdk/2026-12-27.md"
  - "adyen/docs/business-accounts/install-auth-sdk/2026-09-15.md"
tags: [adyen, business-accounts, sca, authentication-sdk, ios, android, web]
---

## Overview

The Adyen Business Accounts guide covers installing the client-side Authentication SDK for Adyen for Platforms. Integrators can check a user's device for Strong Customer Authentication (SCA) eligibility, register it for device binding and authenticate subsequent actions. The SDK also enables out-of-band authentication for Adyen-issued cards (lines 19–35).

## Key takeaways

For native Android (Kotlin or Java), the app must target API 21 or later. Authentication requires API 26 or later and Google Play Services on the cardholder's device. Building with API 36 requires Android Gradle Plugin 8.9.1 or later. The guide limits that configuration to Android 16.0 or later. The Gradle example specifies android-authentication 0.2.1 (lines 39–56, 77–83).

For native iOS, the minimums are iOS 14, Xcode 13.2 and Swift 5.5. For LIVE use, the app must be a TestFlight or App Store release build and must not be an Xcode debug build. Tested support extends through iOS 27.x and Xcode 27.x, with no guarantee for later major versions. Swift Package Manager specifies a minimum SDK version of 1.0.0. Carthage and CocoaPods are alternatives (lines 58–67, 85–110).

For JavaScript, the user's browser must support SCA. Install @adyen/bpscaweb with npm (lines 69–71, 112–118). Device registration and authentication remain separate steps (lines 120–144).

> [!info] Documentation changes
> The 2026-09-15 guide distinguished the Android app target of API 21 or later from the authentication device minimum of API 26 with Google Play Services (lines 47–51). The 2026-12-27 guide retains those requirements, maps the minimums to Android 5.0 and 8.0 respectively, and adds a condition for building with API 36 (lines 47–56). That configuration requires Android Gradle Plugin 8.9.1 or later and is supported only for Android 16.0 or later. It does not raise the general authentication minimum. Both captures retain the iOS toolchain minimums and require a TestFlight or App Store release build for LIVE use, excluding Xcode debug builds in that environment (2026-09-15 lines 53–58, 2026-12-27 lines 58–65). The 2026-12-27 guide adds tested support through iOS 27.x and Xcode 27.x without guaranteeing compatibility with later major versions (line 67). Browser requirements and installation instructions remain unchanged (2026-09-15 lines 60–109, 2026-12-27 lines 69–118). Both captures mark device registration as required and link to device management. The earlier Next steps linked to a general API SCA guide (2026-09-15 lines 111–127). The later list instead marks separate guides for funds transfers and transaction history as required (2026-12-27 lines 120–144). This navigation change does not establish that the general API procedure was withdrawn.

## Related

- [[adyen]] · [[adyen-business-accounts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2022-11-30-modified installation guide, captured 2026-09-15, describes the **client-side Adyen Authentication SDK** used in an Adyen for Platforms integration to check Strong Customer Authentication (SCA) device eligibility, bind a user's device and authenticate later actions. Its PSD2 compliance framing is a historical product statement, not current legal advice. It also says the SDK integration enables out-of-band authentication for Adyen-issued cards, but this page is an installation guide rather than an Issuing card-authorization procedure. Installing a package or meeting device requirements does not prove that a user registered a device, completed an SCA challenge or executed a financial operation.

### Key takeaways · 2026-09-15

- The captured client options are Kotlin or Java for native Android, Swift for native iOS, and JavaScript for web applications. The stated integration context is Adyen for Platforms. Subsequent SCA procedure and device-registration/management guides are separate routes.
- Android: the app targets **API level 21 or later**, while the authentication feature works on devices running **API level 26 or later** and requires **Google Play Services** on the cardholder's device. The installation example pins Gradle dependency `com.adyen.authentication:android-authentication:0.2.1`. An app's minimum target does not imply every supported device can use the feature.
- iOS: the captured minimums are **iOS 14**, **Xcode 13.2** and **Swift 5.5**. For the LIVE environment, the guide says the app must be a **TestFlight or App Store release build**, not an Xcode debug build. It offers Swift Package Manager with repository `https://github.com/Adyen/adyen-authentication-ios` and **minimum version 1.0.0**, plus Carthage and CocoaPods (`AdyenAuthentication`); it does not pin a version for those latter two methods.
- Web: the user's browser must support SCA, and the captured front-end installation command is `npm install @adyen/bpscaweb`. The page provides no web package version or blanket browser-support guarantee.
- These are captured setup/version instructions, not proof of current SDK compatibility, successful availability checks, device binding, challenge completion, Business Account eligibility, an opened account, transfer booking or beneficiary receipt.

### Detail locators · 2026-09-15

- **Opening; Requirements; Client-side requirements** — purpose, Issuing out-of-band mention, Platforms scope and native/web environments.
- **Client-side requirements, Android/iOS/Web tabs** — distinct Android app/device API levels and Google Play Services; iOS toolchain and LIVE build restriction; browser SCA support.
- **Installation, Android/iOS/Web tabs** — pinned Android dependency, iOS package-manager options and SPM minimum, and unversioned web package command.
- **Next steps** — routes to API SCA, device registration and device management; their procedures are not established by package installation.

### Related · 2026-09-15

- [[adyen-business-accounts]] — product and SCA source routes.
- [[source-adyen-docs-business-accounts-how-sca-works]] — separate API SCA challenge overview.
- [[adyen-psd2-sca-and-3d-secure]] — broader authentication context; card 3DS and this SDK's Business Accounts procedures are distinct.

## Raw Sources

- [[raw/adyen/docs/business-accounts/install-auth-sdk/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/business-accounts/install-auth-sdk/2026-09-15|Authentication SDK installation guide, captured 2026-09-15]]
