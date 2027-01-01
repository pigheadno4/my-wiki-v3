---
title: "Adyen Tap to Pay on iPhone with iOS Mobile SDK"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/mobile-ios/build/tap-to-pay"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/mobile-ios/build/tap-to-pay/2026-12-27.md"
  - "adyen/docs/point-of-sale/mobile-ios/build/tap-to-pay/2026-09-15.md"
tags: [adyen, point-of-sale, mobile-pos, ios, tap-to-pay, terminal-api]
---

## Overview

The 2026-12-27 guide explains how a merchant’s iOS POS app uses Terminal API and the iOS Mobile SDK to accept contactless in-person payments on an iPhone. Ask Adyen Support or your account manager to enable the test account. Check device, market, payment method and feature support separately (lines 19–37).

## Key takeaways

Use separate Apple entitlements and app targets for TEST and LIVE. SDK downloads require basic authentication. Sessions require a Checkout webservice credential with an API key and a setup-only client key (lines 76–90, 94–156, 164–186).

The backend posts merchantAccount and the SDK’s setupToken to /auth/certificate, checks for HTTP 201 and returns sdkData. Registered facilitators supply subMerchantData instead of store. Other merchants supply store unless merchant accounts serve as stores (lines 192–220, 238–244, 273–279).

Ensure Apple terms are accepted for the merchant account or store before the first payment. Customer Area acceptance is LIVE-only. The app selects .tapToPay, calls performTransaction and checks the response. Done indicates card reading. Approved indicates authorization (lines 357–364, 448–478, 523–537, 748–750).

If the payment response is missing, Adyen recommends checking status. Only the POS app may send the request. Outer Success means processing ended. Check the nested original result. For Failure with InProgress, repeat only the status check until processing ends. For Failure with NotFound, verify SaleID, ServiceID and POIID before considering a payment retry (lines 599–623).

Refund outcomes usually arrive by Standard webhook. Some unreferenced refunds report outcomes synchronously depending on card scheme and region (lines 32, 539–552). Missing mandatory SDK updates blocks transactions. Clear the session after store reassignment to prevent attribution to the previous store (lines 634, 683–698).

> [!warning] Contradiction
> Conflict in the dated Tap to Pay on iPhone surcharge listings. The 2026-09-15 table said “AU/NZ only” (lines 667–677). The 2026-12-27 table says “NZ Limited availability for US” and adds transaction status (lines 706–717). The wiki identifies the limited US listing as inconsistent with September’s exclusive geographic scope. Australia’s omission does not establish withdrawal. Neither table establishes merchant eligibility or an effective date.
>
> The 2026-10-14 wiki summary of the September guide incorrectly said mandatory updates can block transactions. Both captures say transactions will be blocked if mandatory updates are not carried out (2026-09-15 line 605, 2026-12-27 line 634). The summary also incorrectly assigned acceptance of Apple terms to the merchant account or store. The integrator must ensure acceptance for that account or store before the first payment. The app checks acceptance and displays an iPhone prompt if needed. Customer Area acceptance is LIVE-only (2026-09-15 lines 356–363, 2026-12-27 lines 357–364).
>
> The 2026-10-14 summary also overstated the previous-store attribution risk by grouping reassignment and forced configuration refresh together. Both guides attach that risk to reassignment without clearing the session. Forcing a configuration refresh is a separate best-practice reason to clear it (2026-09-15 lines 646–659, 2026-12-27 lines 683–696).
>
> September asked Support to configure the account without specifying the environment in that instruction. December explicitly names the Adyen test account and also permits contacting the account manager. Both direct readers elsewhere for full eligibility requirements. Neither establishes live enablement (2026-09-15 lines 31–35, 2026-12-27 lines 33–37).
>
> Both guides require the SDK installation ID for payment and reversal headers. December corrects September’s subordinate references to diagnosis requests and identifies the app and backend sources of the ID for each operation (2026-09-15 lines 275–277, 447–452, 558–563, 2026-12-27 lines 277–279, 448–453, 560–565). Both Swift delegate examples omit forwarding setupToken despite the session instructions requiring it (2026-09-15 lines 190–197, 324–346, 2026-12-27 lines 192–199, 325–347).
>
> September went from refunds to diagnosis. December inserts transaction status before diagnosis in the document without prescribing a diagnostic sequence. When a payment response is missing, Adyen recommends checking status and requires the POS app to send any such request. Inspect the nested original result after outer Success. Repeat only the status check for Failure with InProgress. For Failure with NotFound, verify SaleID, ServiceID and POIID before considering a payment retry (2026-09-15 lines 587–601, 2026-12-27 lines 599–626).
>
> The success-screen timeout remains 0.5–4 seconds with a four-second default. December adds optional Close-button hiding for SDK 3.23.0 or later. Neither setting establishes an explicit Cancel action (2026-09-15 lines 479–484, 2026-12-27 lines 480–486). The authorization distinction and usual asynchronous refund outcomes, including the conditional synchronous exception for unreferenced refunds, remain unchanged (2026-09-15 lines 541–550, 708–710, 2026-12-27 lines 543–552, 748–750).
>
> December adds direct expiry retrieval for SDK 3.23.0 or later alongside diagnosis. It also documents resetSession() errors during warm-up and directs the app to wait for warm-up to finish before retrying the reset. SDK 3.24.0 or later throws AdyenPOSError.warmupInProgress and earlier versions throw transactionInProgress (2026-09-15 lines 605, 634–659, 2026-12-27 lines 634, 663–680, 683–698).

## Related

- [[adyen]] · [[adyen-mobile-pos]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's Tap to Pay on iPhone build guide, captured 2026-09-15, explains how a merchant's iOS POS app uses the **iOS Mobile SDK** and Terminal API to accept contactless in-person payments on an iPhone as the payment interface. This is the phone payment path within [[adyen-mobile-pos]], separate from the paired card-reader path, apps installed on Adyen Android payment terminals, and the [[adyen-ios-sdk]] for native online checkout. The dated guide describes integration steps; it does not establish current Apple entitlement, device or regional eligibility, App Store approval, or a successful payment.

### Key takeaways · 2026-09-15

- The POS app must integrate with Terminal API. The guide points to separate iOS system requirements and supported countries/regions, payment methods and functions; it does not enumerate those eligibility sets here. Account setup by Adyen Support, an iPhone, Apple Tap to Pay entitlement, and the relevant test/live setup are gates. Apple TEST and LIVE entitlements are separate; the dated guide says LIVE approval can take several weeks. It lists an Organization-level Apple Developer account and Account Holder role for entitlement requests.
- Downloading the SDK uses a basic-auth credential with **Allow SDK download for POS developers**; session establishment uses a distinct API-key credential with **Checkout webservice** role and a client key. The guide says not to expose the SDK-download password publicly, to store it in `.netrc` with permission `0600`, and that the session client key is a setup prerequisite but is not used later. The app must use separate TEST and LIVE targets and environment-specific SDK packages; the live SDK requires a new live download credential.
- The app's `PaymentServiceDelegate.register(with:)` callback supplies a `setupToken`; the merchant backend calls `/auth/certificate` and returns `sdkData` to the app. The backend uses the applicable test or regional live endpoint and live API key when going live. The request carries `merchantAccount` and `setupToken`; a non-facilitator supplies `store` except when merchant accounts act as stores, while a registered payment facilitator supplies `subMerchantData` instead and must not put that data in Terminal API requests. The older `/checkout/possdk/v68/sessions` route is described as deprecated but still usable in this snapshot.
- Before the first payment, the merchant account or store must accept Apple's Tap to Pay terms. The guide says the Customer Area acceptance route is LIVE-only, while the SDK's link-account prompt can be used on the phone. `warmUp()` is a best-practice preparation step, not a payment. For the payment, use the SDK installation ID as Terminal API `POIID`, create `Payment.Request`, select `.tapToPay` through `getPaymentInterface`, choose SwiftUI or UIKit presentation, invoke `performTransaction`, and inspect the Terminal API response. The iPhone's **Done** screen after card reading is not authorization; the **Approved** screen indicates authorization.
- Referenced refunds use a Terminal API reversal through `performReversal`; unreferenced refunds use a payment request with `PaymentData.PaymentType: Refund`. Refund requests are usually acknowledged synchronously but their outcomes arrive by webhook (`CANCEL_OR_REFUND` or `REFUND_WITH_DATA`); the guide notes a card-scheme/region-dependent synchronous exception for some unreferenced refunds. Diagnosis can inspect stored offline payments, security threats and SDK expiry; mandatory updates can block transactions. Clear the session with `resetSession()` when reassigning a device between merchants/stores or forcing configuration refresh, or transactions can remain attributed to the prior store.

### Detail locators · 2026-09-15

- Raw `## Requirements` and `## 1. Get an entitlement from Apple` (lines 21–88): account, hardware, region and entitlement prerequisites. Linked requirement/support pages require their own reading for current model, OS, country and payment-method coverage.
- Raw `## 2. Add the SDK to your project` and `### Compatibility with Objective-C` (lines 90–155): credential and package setup, separate environment targets, Objective-C `ADY` symbols and package variants. The guide's tutorial link references version `2.0.1`; it is a linked tutorial version, not a claim that this snapshot's SDK is version 2.0.1.
- Raw `## 3. Establish a session` through `#### Endpoints to use` (lines 157–310): backend request, facilitator versus non-facilitator fields, response fields and test/regional live endpoints. The exact endpoint examples use `/softposconfig/v3/auth/certificate`; `## Go live` repeats regional URL templates with `v{version}`.
- Raw `## 4. Enable transactions` through `## 7. Handle a payment` (lines 311–534): delegate lifetime, Apple terms, optional warm-up/progress observer (SDK 3.18+; callback off main thread), payment-interface selection and presentation. The education-screen example is scoped to SDK 3.9.0+ and iOS 18+, with an `@available(iOS 18.4, *)` sample annotation; do not generalize it to every iOS version.
- Raw `## 8. Handle a refund` through `## 10. (Optional) Clear the session token` (lines 536–661): refund acknowledgement/outcome distinction, diagnosis, SDK expiry and session reset.
- Raw `## Other supported features`, `## Follow UI guidelines`, `## Test your solution` and `## Go live` (lines 663–775): dated feature table (including surcharge marked AU/NZ only), UI/approval distinction, test SDK plus Sandbox Apple Account and Adyen test-card steps, and live setup. The test flow is an instruction, not evidence that a transaction was executed.

### Related · 2026-09-15

- [[adyen-mobile-pos]] — merchant-device Mobile POS concept and sibling iOS interface route.
- [[adyen-terminal-api]] — in-person request/response boundary.
- [[adyen-mobile-card-readers]] — separate paired-reader hardware path.
- [[adyen-ios-sdk]] — separate online-checkout native SDK.
- [[adyen]] — provider context.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/mobile-ios/build/tap-to-pay/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/mobile-ios/build/tap-to-pay/2026-09-15|Tap to Pay on iPhone build guide, fetched 2026-09-15]]
