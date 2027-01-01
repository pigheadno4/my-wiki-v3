---
title: "Adyen Mobile POS"
type: concept
category: technology
tags: [adyen, point-of-sale, mobile-pos, in-person-payments]
---

## Definition

Adyen's Mobile POS documentation covers in-person payment solutions using a merchant mobile device. The 2026-09-15 Android overview describes accepting payment on an Android device such as a phone, or using the mobile device with a card reader. It names Tap to Pay on Android, Card reader on Android, and Android Payments app as distinct Android solution routes. This hub does not itself establish the implementation or eligibility conditions for any route.

## Evidence boundary

The 2026-09-15 API Explorer overview labels **POS Mobile API v68** deprecated and points to the SoftPOS configuration API. Its Android/iOS SDK mutual-authentication and `POST /sessions` summary do not establish that every POS Mobile SDK version or payment route is deprecated, nor do they provide a session schema or successful payment outcome. [[source-adyen-api-explorer-possdk-latest-overview]]


The Android overview sends readers to separate requirements, security, checklist, build, management and error guides. It does not state device/OS or regional support, SDK/API versions, account eligibility, go-live approval, or successful payment execution. Keep this mobile-device route distinct from [[adyen-android-terminals]] (apps on Adyen payment terminals), [[adyen-android-sdk]] (native online checkout), and the device-specific [[adyen-mobile-card-readers]] concept. An iOS Mobile POS overview can contribute a separate source route after its own evidence review.

## iOS Repository Baseline: `AdyenPOS@3.22.0`

The separately versioned `adyen/adyen-pos-mobile-ios` repository supplies binary SDK distribution metadata and SwiftUI/UIKit integration samples, not the SDK's internal implementation. Its 3.22.0 sample targets link `AdyenPOSTEST`; the manifest also declares LIVE products. This is merchant-device in-person payment evidence, distinct from [[adyen-ios-sdk]] for online checkout. See [[source-github-adyen-pos-mobile-ios]] and [[changelog-github-adyen-pos-mobile-ios]].

The shared model retains PaymentService and its delegate, obtains installationId, encodes a Terminal API payment request, selects tapToPay or cardReader and performs the transaction. SwiftUI uses viewModifier with transactionModal; UIKit presents from a view controller. Warm-up errors are suppressed and responses/errors are printed, not reconciled as a production payment outcome. The resolved TerminalAPIKit dependency belongs to another repository and is not part of this implementation evidence.

> [!warning] Contradiction
> The sample registration comment says to supply setupToken to the merchant backend, but the implementation does not put it in the request. It uses a placeholder URL and ignores HTTP status. Follow the backend session requirement, not this incomplete snippet as a working session integration. The exact code and evidence limits are retained in [[source-github-adyen-pos-mobile-ios]].

The 3.22.0 release notes announce language/fallback/UI corrections and an NYC1 PIN support expiry of 2027-04-13; that is not a universal Tap to Pay or all-version expiry. README links still target 3.21.0 documentation. Sample target iOS 18.4 settings, entitlement-file presence and binary checksums do not independently prove current SDK requirements, Apple provisioning, regional/live enablement or successful payments.

## Independent TEST-Only iOS Repository: `AdyenPOS@3.22.0`

The separate `adyen/adyen-pos-mobile-ios-test` release at SHA `5e2234351d6164f11911d09efed4630fe82e0050` distributes only AdyenPOSTEST and ADYPOSTEST for the Adyen TEST environment. It shares the package name/version with the main repository, not its repository identity or evidence history. Its seven retained sample Swift files match the main repository's baseline; this is not a newer payment-flow implementation. See [[source-github-adyen-pos-mobile-ios-test]] and [[changelog-github-adyen-pos-mobile-ios-test]].

This TEST snapshot adds an important configuration distinction: its SwiftUI target declares Bluetooth/camera usage descriptions and has no target deployment override, leaving project-level iOS 17.0 applicable in the retained settings; UIKit explicitly sets 18.4. The main repository's four target configurations instead explicitly set 18.4. Neither snapshot proves the SDK's actual supported OS floor, successful signing or payment execution. Declared TEST binary checksums match across the manifests, but downloaded binary contents were not compared.

> [!warning] Contradiction
> This TEST repository has the same unfinished registration contract: comments require sending setupToken to a merchant backend, while the code never forwards it, uses a placeholder URL and ignores HTTP status. Its own source [[source-github-adyen-pos-mobile-ios-test]] retains the reciprocal warning; do not treat matching sample code as a working session integration.

Release announcements and stale 3.21.0 README documentation links are preserved separately for this exact TEST release. TEST-only metadata is not live-environment enablement evidence.

## December 27, 2026 guide revisions

> [!warning] Mobile feature tables changed between September and December
> For card readers on Android and iOS, September marked surcharges unsupported. December lists limited US availability. For Tap to Pay on Android and iPhone, September limited surcharges to Australia and New Zealand. December names New Zealand and lists limited US availability. The omission of Australia cannot establish withdrawal. Check the merchant, market and integration before relying on a feature. [[source-adyen-docs-point-of-sale-mobile-android-build-card-reader]] [[source-adyen-docs-point-of-sale-mobile-ios-build-card-reader]] [[source-adyen-docs-point-of-sale-mobile-android-build-tap-to-pay]] [[source-adyen-docs-point-of-sale-mobile-ios-build-tap-to-pay]]
>
> The Android reader and Tap to Pay on Android guides also move store-and-forward payments from unsupported to limited availability. This change alone establishes neither an effective date nor eligibility for a particular device. [[source-adyen-docs-point-of-sale-mobile-android-build-card-reader]] [[source-adyen-docs-point-of-sale-mobile-android-build-tap-to-pay]]

**iOS development and launch.** The iOS requirements guide moves the documented development minimum from Xcode 16 to Xcode 26. For MPoC security benefits and optimal Tap to Pay on iPhone performance, December’s security guide recommends the latest iOS version available for the device. The September wording specified iOS 18.4 or later for those benefits. Check supported device and OS versions separately. [[source-adyen-docs-point-of-sale-mobile-ios-requirements]] [[source-adyen-docs-point-of-sale-mobile-ios-security]]

For live SDK 3.24.0 or later, December’s iOS checklist adds an App Store Connect privacy update for Diagnostics > Crash Data before Apple submission. Separate live and test card readers. Both the Android and iOS reader guides warn that connecting a live reader even once to a POS app using the test environment permanently prevents live processing on that reader. [[source-adyen-docs-point-of-sale-mobile-android-build-card-reader]] [[source-adyen-docs-point-of-sale-mobile-ios-build-card-reader]] Both December checklists require a penny test on one reader from each batch before distribution to stores. [[source-adyen-docs-point-of-sale-mobile-ios-checklists]] [[source-adyen-docs-point-of-sale-mobile-ios-build-card-reader]] [[source-adyen-docs-point-of-sale-mobile-android-checklists]]

**Android Payments app expiry.** The earlier wiki guidance implied a reader fallback after app expiry. Both Android management captures state that each Payments app version expires six months after release. Tap to Pay then stops. Their reference to reader transactions without PIN conflicts with both Mobile POS comparisons, which say the separate Android Payments app supports only Tap to Pay. The wiki finds no supported reader fallback for that app. [[source-adyen-docs-point-of-sale-mobile-android-manage]] [[source-adyen-docs-point-of-sale-ipp-mobile]]

**Android Mobile SDK.** For the SDK, expiry six months after release blocks Tap to Pay and card reader transactions with PIN. Reader transactions without PIN can continue. Removal twelve months after SDK expiry blocks all transactions on that SDK version. This schedule concerns the SDK. [[source-adyen-docs-point-of-sale-mobile-android-manage]]

**Android live credentials.** The September and December Android checklists’ Payments app sections list a credential with only the Allow SDK download for POS developers role. The December build guide requires a new live API key with the Adyen Payments app role. The download role alone does not establish permission for app operations. The roles are not interchangeable on this evidence, and the separate app option does not require integrating the Mobile SDK into the merchant’s POS app. [[source-adyen-docs-point-of-sale-mobile-android-checklists]] [[source-adyen-docs-point-of-sale-mobile-android-build-payments-app]] [[source-adyen-docs-point-of-sale-ipp-mobile]]

## Sources

- [[source-adyen-api-explorer-payments-app-latest-post-merchants-merchantid-paymentsapps-installationid-revoke]] — Payments App API v1 merchant/installation revocation operation (captured 2026-11-07); authentication-management endpoint with a required Payments App role and no specified propagation timing or payment result.


- [[source-adyen-api-explorer-payments-app-latest-get-merchants-merchantid-stores-storeid-paymentsapps]] — 2026-11-07-captured Payments App API v1 store-scoped instance list, with optional status filter and instance IDs; listing does not establish a new boarding or payment outcome.


- [[source-adyen-api-explorer-payments-app-latest-post-merchants-merchantid-stores-storeid-generatepaymentsappboardingtoken]] — Payments App API v1 store-level boarding-token creation reference (captured 2026-11-07) for Android app installation authentication.


- [[source-adyen-api-explorer-payments-app-latest-get-merchants-merchantid-paymentsapps]] — 2026-11-07 Payments App API v1 merchant-level instance list reference; optional status filter and per-instance installation, merchant account, optional store, and status fields.


- [[source-adyen-api-explorer-payments-app-latest-post-merchants-merchantid-generatepaymentsappboardingtoken]] — 2026-11-07-captured Payments App API v1 merchant-level boarding-token creation for a request token; returned token and installation ID do not prove app boarding or payment execution.


- [[source-adyen-api-explorer-possdk-latest-post-sessions]] — 2026-09-15 POS Mobile SDK `v68` test `POST /sessions` contract for mobile in-person communication-session creation and SDK response-authentication data.


- [[source-adyen-api-explorer-softpos-configuration-api-latest-post-auth-certificate]] — 2026-09-15 SoftPOS configuration API v3 session-creation contract for Mobile SDK setup-token exchange, installation identity, SDK response-authentication data and conditional facilitator fields.


- [[source-adyen-api-explorer-softpos-configuration-api-latest-overview]] — 2026-09-15 SoftPOS configuration API v3 overview for Android/iOS Mobile SDK mutual-authentication sessions, API/client-key setup and regional TEST/live endpoints; operation list is not payment outcome evidence.


- [[source-adyen-api-explorer-possdk-latest-overview]] — 2026-09-15 deprecated POS Mobile API v68 overview for Android/iOS SDK mutual authentication, API/client key setup, test/live URL versioning and a /sessions navigation route; no session or payment-result schema.


- [[source-adyen-api-explorer-payments-app-latest-overview]] — Payments App API v1 endpoint index (captured 2026-09-15) for Android app boarding-token, listing and installation-authentication revocation routes at merchant/store scope.


- [[source-github-adyen-pos-mobile-ios-test]] - independent TEST-only 3.22.0 binary distribution and sample/build-setting baseline.
- [[changelog-github-adyen-pos-mobile-ios-test]] - repository-qualified TEST release history, separate from the main distribution.

- [[source-github-adyen-pos-mobile-ios]] — exact-SHA AdyenPOS 3.22.0 distribution and complete integration samples, with incomplete-registration and binary-runtime boundaries.
- [[changelog-github-adyen-pos-mobile-ios]] — package-qualified initial baseline and version-specific release announcements.

- [[source-adyen-docs-point-of-sale-firmware-release-notes]] — 2026-12-27 · Adyen’s 2026-12-27 POS release notes cover physical terminal software and the separate mobile iOS SDK, Android SDK and Android Payments app release histories.


- [[source-adyen-docs-point-of-sale-mobile-android-requirements]] — 2026-09-15 Android Mobile device/OS/security requirements and card-reader/dock-specific NYC1, PIN, SDK and firmware gates; region and method availability remain separate.


- [[source-adyen-docs-point-of-sale-mobile-ios-build]] — 2026-09-15 iOS Mobile self-build landing page for shared SDK and conditional Tap to Pay/card-reader coexistence, server session and Terminal API tasks, and the two detailed build routes.


- [[source-adyen-docs-point-of-sale-mobile-android-build]] — Android Mobile build overview (2026-09-15 snapshot) for embedded SDK Tap-to-Pay/card-reader work versus separate Payments app Terminal API and boarding route.


- [[source-adyen-docs-point-of-sale-mobile-ios-security]] — 2026-12-27 · Adyen’s 2026-12-27 iOS Mobile POS security guide covers Tap to Pay on iPhone compliance and Mobile SDK safeguards for Tap to Pay and card-reader payments.


- [[source-adyen-docs-point-of-sale-mobile-android-security]] — Android Mobile security guide (2026-09-15 snapshot) for SDK attestation/encryption claims, server-held credentials, insecure-Wi-Fi cancellation and distinct PCI MPoC assessment scope for SDK integrations versus the Payments app.


- [[source-adyen-docs-point-of-sale-mobile-ios-requirements]] — 2026-12-27 · Adyen’s 2026-12-27 iOS Mobile system requirements guide covers Tap to Pay on iPhone and Card reader on iOS, including countertop docking.


- [[source-adyen-docs-point-of-sale-mobile-ios-checklists]] — 2026-12-27 · Adyen’s 2026-12-27 iOS Mobile checklist covers testing and launching Tap to Pay on iPhone or NYC1 card reader integrations, including optional NYC1 docks.


- [[source-adyen-docs-point-of-sale-mobile-ios-understand]] — iOS Mobile SDK concept guide (2026-09-15 snapshot) for backend communication session, Terminal API transaction flow, PIN presentation and reader/dock UI boundaries.


- [[source-adyen-docs-point-of-sale-mobile-android-checklists]] — 2026-12-27 · Adyen’s 2026-12-27 Android Mobile checklists cover testing and launching SDK-based Tap to Pay and NYC1 reader integrations or Tap to Pay through the Adyen Payments app.


- [[source-adyen-docs-point-of-sale-ipp-mobile]] — 2026-12-27 · Adyen’s 2026-12-27 Mobile POS guide compares Tap to Pay and card readers on Android and iOS, including the Android Payments app option.


- [[source-adyen-docs-point-of-sale-mobile-ios-troubleshooting]] — 2026-12-27 · Adyen’s 2026-12-27 iOS Mobile SDK troubleshooting guide covers device security and Swift errors for Tap to Pay on iPhone and NYC1 card readers.


- [[source-adyen-docs-point-of-sale-mobile-android-troubleshooting]] — 2026-12-27 · The 2026-12-27 Android Mobile troubleshooting guide covers Android Mobile SDK device and payment security errors and Android Payments app UI and App Link failures.


- [[source-adyen-docs-point-of-sale-mobile-android-understand]] — Android Mobile solution comparison (2026-09-15 webpage snapshot): embedded SDK for Tap to Pay/card reader versus separate Tap-to-Pay-only Payments app, with distinct session, App Link, PIN, reader-UI and kiosk conditions.


- [[source-adyen-docs-point-of-sale-mobile-ios-manage]] — 2026-12-27 · The 2026-12-27 Adyen iOS Mobile management guide covers deployment and maintenance for Tap to Pay on iPhone and Card reader on iOS.


- [[source-adyen-docs-point-of-sale-mobile-android-manage]] — 2026-12-27 · The 2026-12-27 Android Mobile management guide covers go-live and maintenance for merchant-built Tap to Pay and Card reader integrations and separate Android Payments app maintenance.


- [[source-adyen-docs-point-of-sale-mobile-ios-build-card-reader]] — 2026-12-27 · The 2026-12-27 Adyen POS Mobile SDK guide covers building an iOS Terminal API app for NYC1 card readers connected by Bluetooth or USB through a dock.


- [[source-adyen-docs-point-of-sale-mobile-android-build-payments-app]] — 2026-12-27 · The 2026-12-27 Android Payments app build guide covers Tap to Pay through Android App Links from an installed or browser-based Terminal API POS app without integrating the POS Mobile SDK.


- [[source-adyen-docs-point-of-sale-mobile-ios-build-tap-to-pay]] — 2026-12-27 · The 2026-12-27 build guide explains how a merchant’s iOS POS app integrates the Adyen iOS Mobile SDK and Terminal API for Tap to Pay on iPhone.


- [[source-adyen-docs-point-of-sale-mobile-android-build-tap-to-pay]] — 2026-12-27 · The 2026-12-27 Tap to Pay on Android build guide covers integrating the Mobile SDK with a Terminal API POS app for contactless payments through the mobile device’s own NFC reader.


- [[source-adyen-docs-point-of-sale-mobile-android-build-card-reader]] — 2026-12-27 · The 2026-12-27 Adyen Mobile SDK for Android build guide covers integrating an NYC1 card reader with a merchant’s Terminal API POS app.


- [[source-adyen-docs-point-of-sale-mobile-ios]] — 2026-09-15 Adyen iOS Mobile solutions overview for merchant iOS POS app initiation, Tap to Pay on iPhone versus paired card-reader interface, and their shared Mobile SDK with Terminal API prerequisite.


- [[source-adyen-docs-point-of-sale-mobile-android]] — Android Mobile solutions overview captured 2026-09-15; three solution routes and navigation to conditions and lifecycle guides.
