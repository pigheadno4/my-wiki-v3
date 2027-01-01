---
title: "Adyen iOS Mobile SDK card-reader solution"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/mobile-ios/build/card-reader"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/point-of-sale/mobile-ios/build/card-reader/2026-12-27.md"
  - "adyen/docs/point-of-sale/mobile-ios/build/card-reader/2026-09-15.md"
tags: [adyen, point-of-sale, mobile-pos, ios, card-reader, terminal-api]
---

## Overview

The 2026-12-27 guide covers an iOS Terminal API POS app using Adyen’s POS Mobile SDK and an NYC1 reader over Bluetooth or USB through a dock. The shopper presents a card or wallet to the reader. The wiki identifies an apparent conflict with the iPhone-tap summary because the detailed payment instructions select .cardReader (lines 21–23, 69–72, 698, 761–772).

## Key takeaways

Label and reserve the assigned test reader for testing. Connecting a live reader even once to a test-environment app permanently prevents live payments. Separate test and live targets, SDKs and credentials are required (lines 31–39, 120, 1137–1164).

The backend exchanges the SDK setup token at /auth/certificate and returns sdkData. Registered payment facilitators supply subMerchantData there and omit store. Other merchants omit subMerchantData and supply store unless merchant accounts serve as stores (lines 178–185, 206, 226–230, 259–265).

If a payment response is missing, Adyen recommends checking status from the POS app only. Outer Success means the transaction ended. Inspect the nested original result. For Failure with InProgress, repeat only the status request until an end state. For Failure with NotFound, verify the original SaleID and ServiceID and SDK POIID before considering a payment retry (lines 901–924).

Transactions will be blocked if mandatory SDK updates are missed. Required reader or dock firmware must be installed by its deadline. USB neither exposes nor completes Bluetooth-layer updates (lines 505–520, 936). The test-build simulator supports device management only (lines 1041–1066).

> [!warning] Contradiction
> Conflict between the dated iOS reader feature tables concerns surcharge. The 2026-09-15 table marked it unsupported (lines 969–979). The 2026-12-27 table reports limited US availability, adds transaction status and still excludes tax-free shopping (lines 1008–1019). Neither table establishes individual merchant eligibility or an effective date. Both guides instruct integrators to check market, payment-method and functionality support (2026-09-15 line 35 and 2026-12-27 line 37).
>
> The 2026-09-15 guide required a test reader and separate app targets and described live credentials (lines 34–36, 118, 1093–1118). The 2026-12-27 guide adds an irreversible hardware warning. Label test readers and reserve them for testing. Connect live readers exclusively to the live app even during launch preparation. A single connection to a test-environment app permanently prevents that reader from processing live payments (lines 38, 120, 1137–1145).
>
> The 2026-09-15 payment and reversal subsections called their installation-ID examples diagnosis requests (lines 703–708, 860–865). The 2026-12-27 text correctly names payment and reversal and retains the SDK installation ID as MessageHeader.POIID (lines 704–709, 862–867). Both captures retain the apparent discrepancy the wiki identifies between the iPhone-tap summary and the detailed .cardReader instructions (2026-09-15 lines 19–21, 67–70, 760–771 and 2026-12-27 lines 21–23, 69–72, 761–772).
>
> September proceeded from refunds to diagnosis (2026-09-15 lines 889–903). December recommends an app-only transaction status request when the payment response is missing. Outer Success requires checking the nested original result. Failure with InProgress requires repeating only the status request until an end state. Failure with NotFound calls for verifying SaleID, ServiceID and POIID before considering a retry of the original transaction (2026-12-27 lines 901–924).
>
> Both guides describe automatic success-screen dismissal after four seconds by default, configurable from 0.5 to 4 seconds. The SwiftUI and UIKit examples use two seconds. December adds optional hiding of the normally visible Close button from SDK 3.23.0. Neither dismissal nor Close describes an explicit Cancel action (2026-09-15 lines 781–786, 802–820 and 2026-12-27 lines 782–788, 803–822).
>
> The 2026-10-14 wiki incorrectly described refund requests as asynchronous acknowledgments. Both captures say the usual Terminal API response acknowledges receipt of the request. Adyen subsequently reports the outcome through CANCEL_OR_REFUND for a referenced refund or REFUND_WITH_DATA for an unreferenced refund. Depending on card scheme and country or region, an unreferenced refund can instead return a synchronous outcome in acquirerResponseCode (2026-09-15 lines 841–852 and 2026-12-27 lines 843–854).
>
> The 2026-10-14 wiki also misleadingly said mandatory SDK updates can block transactions. Both guides say transactions will be blocked if mandatory SDK updates are not carried out (2026-09-15 line 907 and 2026-12-27 line 936). Both expose SDK expiry through diagnosis. December adds direct expiry lookup through PaymentService.sdkExpirationDate from SDK 3.23.0, with a possible unableToRetrieveSDKExpirationDate error (2026-09-15 lines 936–944 and 2026-12-27 lines 965–983).
>
> Separately, the 2026-10-14 wiki placed firmware refusal after requiredDate. Both guides say transactions will be refused by that date if the required reader or dock firmware remains uninstalled (2026-09-15 lines 506–519 and 2026-12-27 lines 507–520).
>
> The 2026-10-14 wiki’s blanket session-reset instruction overstated a best practice. Both guides recommend clearing the session after merchant or store reassignment to prevent attribution to the previous store. A new session is established at the next transaction or warm-up. December adds that calling resetSession during warm-up throws warmupInProgress from SDK 3.24.0 and transactionInProgress in earlier versions. Wait for warm-up to finish before retrying the reset (2026-09-15 lines 948–961 and 2026-12-27 lines 985–1000).

## Related

- [[adyen]] · [[adyen-mobile-card-readers]] · [[adyen-mobile-pos]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This dated Adyen guide describes building an iOS POS app with the POS Mobile SDK and an NYC1 card reader as the payment interface. The POS app initiates Terminal API requests; the reader accepts tap, insert, swipe or wallet presentation and connects by Bluetooth or by USB through an optional dock. This in-person SDK and reader route is distinct from online Adyen iOS Checkout SDKs, an app installed on an Adyen Android payment terminal, and the separate Tap to Pay on iPhone mobile path. See [[adyen]], [[adyen-mobile-pos]] and [[adyen-mobile-card-readers]].

### Key takeaways · 2026-09-15

- Prerequisites include a Terminal API-integrated POS app, supported iOS device and region/payment functionality, a test NYC1 reader assigned to the store, a basic-auth credential with **Allow SDK download for POS developers**, and a separate API-key/client-key credential with **Checkout webservice** for the backend session. PIN transactions require an NYC1 model. The guide says US NYC1 PIN support can be disabled through Support from iOS Mobile SDK 3.12.0. Check current support and eligibility separately.
- The backend exchanges the SDK's setup token at `/auth/certificate` and returns `sdkData` to the app; use the installation ID as Terminal API `MessageHeader.POIID`. A non-payment facilitator supplies `store` unless merchant accounts are used as stores. A registered payment facilitator instead supplies `subMerchantData` in the session request and must not place it in Terminal API requests. The guide recommends migration from deprecated `/checkout/possdk/v68/sessions` endpoints.
- SDK test and live packages need separate Xcode app targets. Keep the download password out of publicly accessible code; the `.netrc` setup calls for mode `0600`. Going live requires a live SDK/basic-auth credential, a distinct live API key for sessions, and the applicable regional live `/auth/certificate` endpoint. This snapshot does not establish current endpoint availability.
- The app must configure Bluetooth and camera permissions for pairing; a dock additionally needs the external-accessory protocol and, for App Store submission, Adyen's MFi PPID in Review Notes. To prevent the POS device's own Apple Pay passes from responding to a nearby reader, the guide requires an Apple entitlement and foreground pass-presentation suppression.
- Operators need reader/dock management and firmware updates through the SDK's built-in screens or a custom UI. Check for updates regularly and prompt users; after a `requiredDate`, transactions are refused until required firmware is installed. Reader Bluetooth-layer updates require Bluetooth and cannot complete over USB. Optional periodic reconnects can significantly reduce reader battery life.
- For a payment, create a Terminal API payment request, instantiate the SDK `Payment.Request` with `Payment.Request(data:)` using that request, select `.cardReader`, invoke `performTransaction` with the SwiftUI or UIKit presentation mode, and inspect the Terminal API response. A referenced refund uses `Reversal.Request`/`performReversal`; an unreferenced refund uses a payment request with `PaymentData.PaymentType=Refund`. Refund requests are usually asynchronous acknowledgments: use `CANCEL_OR_REFUND` or `REFUND_WITH_DATA` webhook outcomes, with the documented scheme/region exception for synchronous unreferenced refunds. The guide gives no general cancellation flow.
- Diagnosis can surface stored offline payments, security issues and SDK expiry; mandatory SDK updates can block transactions. Clear the session with `PaymentService.resetSession()` after a store or merchant reassignment so subsequent transactions do not remain associated with the prior store, and re-establish a session. The support table lists store-and-forward, partial/pre-authorization and refunds, but marks surcharge and tax-free shopping unsupported for this reader solution.
- The simulated reader tests device-management UI only in test builds. It cannot run transactions and should be disabled before test payments; actual test transactions use the test SDK and Adyen POS test cards. None of the guide's examples proves a completed payment.

### Detail locators · 2026-09-15

- `## Requirements`, `## 1. Add the SDK to your project`, `### Compatibility with Objective-C`: hardware, account permissions, Swift Package products and separate environments.
- `## 2. Establish a session`, `#### Implement the request`, `#### Endpoints to use`: backend setup token exchange, facilitator/store fields, installation ID and regional endpoint examples.
- `## 3. Enable transactions` through `## 7. Manage the Device Manager UI`: SDK delegate, warm-up, iOS permissions and Apple Pay suppression, reader/dock pairing and required firmware behavior.
- `## 8. Handle a payment`, `## 9. Handle a refund`, `## 10. Diagnose the device`, `## 11. (Optional) Clear the session token`: Terminal API calls, asynchronous refund outcomes, offline/security/expiry diagnosis and reassignment.
- `## Other supported features`, `## Test your solution`, `## Go live`: feature table, simulator boundary, test cards, live credentials and regional endpoints.

### Source caveat · 2026-09-15

The `## How it works` summary unexpectedly describes a Tap to Pay on iPhone component and tapping on the iPhone, while the page's title, opening, requirements and detailed payment step explicitly select a `.cardReader` payment interface. Treat that summary as an apparent editorial conflict; do not infer a Tap to Pay flow for this reader integration from it.

### Related · 2026-09-15

- [[adyen-mobile-pos]] — planned primary route for the SDK mobile POS paths, pending coordinator approval.
- [[adyen-mobile-card-readers]] — NYC1 hardware and dock context.
- [[adyen-terminal-api]] — in-person request and response structure.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/mobile-ios/build/card-reader/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/mobile-ios/build/card-reader/2026-09-15|Adyen card reader solution for iOS, captured 2026-09-15]]
