---
title: "Adyen Card reader solution for Android"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/mobile-android/build/card-reader"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/mobile-android/build/card-reader/2026-12-27.md"
  - "adyen/docs/point-of-sale/mobile-android/build/card-reader/2026-09-15.md"
tags: [adyen, point-of-sale, mobile-pos, android, card-readers, terminal-api]
---

## Overview

The 2026-12-27 Adyen Mobile SDK guide covers a Terminal API POS app on a commercial Android mobile device that is not a payment terminal. The shopper presents a card or wallet at an NYC1 reader connected by Bluetooth, a USB dock or direct USB with Android USB host support (lines 21–40, 60–64, 492).

## Key takeaways

Label test readers and reserve them for testing. Even during launch preparation, connect live readers only to the live app. One connection to an app using the test environment permanently prevents that reader from processing live payments (lines 38–39, 1114–1116).

Set minSdkVersion to at least 26. SDK initialization requires Android 12 or later. Use separate download and session credentials. Debug artifacts access only test and release artifacts only live (lines 32–33, 74–78, 125, 1130).

The backend posts merchantAccount and the SDK setupToken to /auth/certificate, checks for HTTP 201 and returns sdkData to the app. The app selects CardReader and checks the payment result. Adyen recommends checking transaction status if the response is missing (lines 174–181, 255–261, 830–871, 972–994).

Store-and-forward offline payments have limited availability and require the additional module for the build variant. Surcharge has limited US availability. Tax-free shopping remains unsupported (lines 127–137, 1082–1084, 1133–1143).

Reader and dock firmware updates require action. Transactions will be blocked if mandatory SDK updates are missed (lines 623–634, 698–709, 1000–1004).

> [!warning] Contradiction
> Conflict in the wiki’s dated feature guidance. The 2026-09-15 Android card reader table marked store-and-forward offline payments, surcharge and tax-free shopping unsupported (lines 1063–1073). The 2026-12-27 table lists limited availability for store-and-forward and limited US availability for surcharge. Tax-free shopping remains unsupported (lines 1074–1085). December adds conditional debug and release dependencies for store-and-forward (lines 125–137, 1130–1143). Neither capture establishes individual eligibility or an effective date. Both limitations rows direct readers to separate coverage information (2026-09-15 line 35, 2026-12-27 line 37).
>
> The 2026-09-15 setup and launch instructions described test equipment and separate environments (lines 36–38, 1088–1115). The 2026-12-27 guide explicitly warns that even one connection to an app using the test environment permanently prevents that reader from processing live payments. It directs merchants to label test readers and keep live readers exclusively on the live app, including during launch preparation (lines 38–39, 1114–1116).
>
> September already recommended checking status when the POS app received no payment response (2026-09-15 lines 968–985). December adds a supported-feature row and specifies the SDK installation ID in MessageHeader.POIID and the original SaleID and ServiceID in TransactionStatusRequest.MessageReference (2026-12-27 lines 972–996, 1085). Both captures distinguish a failed original transaction from a missing match, either of which can produce success=false.
>
> The wiki summary of the 2026-09-15 capture incorrectly attributed transaction blocking to mandatory SDK updates. Both guides say transactions will be blocked if mandatory SDK updates are not carried out. Both recommend diagnosis to check for blocking security threats and SDK expiry (2026-09-15 lines 989–993, 2026-12-27 lines 1000–1004).
>
> The earlier wiki summary also overstated the requirement for every integration to build its own firmware prompts and update flows. Both guides provide built-in screens and default alerts, strongly recommend additional reminders and require custom UIs to check regularly, handle updates and show prompts, progress and results (2026-09-15 lines 500–515, 544–565, 619–630, 694–705, 2026-12-27 lines 504–519, 548–569, 623–634, 698–709). Both describe clearing the session after merchant or store changes as a best practice to prevent transactions remaining attributed to the previous store (2026-09-15 lines 1030–1043, 2026-12-27 lines 1041–1054).

## Related

- [[adyen]] · [[adyen-mobile-pos]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's Card reader on Android build guide, captured 2026-09-15, describes a merchant Android POS app using the Adyen Mobile SDK and Terminal API to initiate in-person payments on an NYC1 card reader. The Android device starts and displays the flow; the shopper presents a card or wallet at the reader, connected by Bluetooth or USB. This is the [[adyen-mobile-pos]] reader path, with [[adyen-mobile-card-readers]] covering the hardware; it is separate from apps installed on [[adyen-android-terminals]] and from the [[adyen-android-sdk]] for online checkout. [[adyen]]

### Key takeaways · 2026-09-15

- The app must already integrate with Terminal API. The documented hardware is an Android commercial off-the-shelf device that is not a payment terminal plus an Adyen NYC1 reader; PIN transactions require the NYC1 model identified by the guide. Test setup calls for Support to enable Mobile solutions on the test account, and a test reader assigned to a store. Country, payment-method and feature availability is routed to a separate support page; this dated guide alone does not establish current entitlement.
- The app requires `minSdkVersion` 26 or higher, but the SDK initializes only on Android 12 or later. A credential with only **Allow SDK download for POS developers** downloads the SDK; a different credential with an API key, client key and **Checkout webservice** role establishes a session. Debug artifacts access test and release artifacts access live. The backend calls SoftPOS Configuration `/auth/certificate` with the SDK setup token, then supplies `sdkData` to the app; `store` and `subMerchantData` have different merchant versus registered payment-facilitator conditions. For a facilitator, the guide says not to put sub-merchant data in Terminal API requests.
- The app or backend creates a Terminal API payment request with the SDK installation ID as `MessageHeader.POIID`; the app selects `CardReader` as the payment interface and passes the request to the SDK. The SDK returns a Terminal API response to the app. If the shopper does not present a payment method within 30 seconds, the request times out and another request is needed. A missing payment response calls for transaction-status checking, not an assumed success.
- Reader and dock firmware updates do not happen automatically. The app must check regularly, provide update flows, and prompt users; a returned required date can mark when transactions will be refused without an update. Some reader updates require Bluetooth, so USB connection alone cannot complete them. Bluetooth sleep can delay reconnection; frequent reconnect timers can reduce reader battery life.
- Referenced refunds use a reversal request; unreferenced refunds use a payment request with refund payment type. Refund responses usually acknowledge receipt, while Standard webhooks report the outcome (`CANCEL_OR_REFUND` or `REFUND_WITH_DATA`); some unreferenced refunds can return synchronous outcome information depending on scheme and country. Clear the SDK session when switching merchant account or store so a reassigned device does not keep attributing transactions to the previous store. Diagnosis can surface blocking security threats and SDK expiry; mandatory SDK updates can block transactions.

### Detail locators · 2026-09-15

- Raw `## Requirements` and `## How it works` (lines 23–67): POS app, credentials, NYC1/COTS hardware, test setup and reader payment sequence.
- Raw `## 1. Add the SDK to your project` and `## 2. Establish a session` (lines 68–291): Android/SDK gates, distinct credential roles, build variants, backend certificate request, facilitator/store conditions, response and regional endpoints. The old `/checkout/possdk/v68/sessions` endpoints are described as being deprecated.
- Raw `## 3. Enable transactions` through `## 6. Manage the Device Manager UI` (lines 292–752): authentication callback, SDK initialization by version, warm-up, reader preparation, pairing/USB connection and firmware update flows. Initialization advice changes at SDK 2.6.0; hiding built-in update indicators requires 2.18.0 or later.
- Raw `## 8. Handle a payment` through `## 12. (Optional) Clear the session token` (lines 815–1044): CardReader payment interface, response timeout, refund webhooks, transaction status, diagnosis and session clearing.
- Raw `## Other supported features` through `## Go live` (lines 1057–1140): dated feature table, test-card steps, live account, separate live SDK/session keys, regional live endpoint and app registration. The table marks store-and-forward offline payments, surcharge and tax-free shopping unsupported for this path.

### Related · 2026-09-15

- [[adyen-mobile-pos]] — merchant-device Mobile POS integration route.
- [[adyen-mobile-card-readers]] — NYC1 reader and dock hardware context.
- [[adyen-terminal-api]] — request and response model used by this SDK flow.
- [[adyen-android-terminals]] — apps installed on Adyen payment terminals.
- [[adyen-android-sdk]] — separate native online-checkout SDK.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/mobile-android/build/card-reader/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/mobile-android/build/card-reader/2026-09-15|Card reader solution for Android, fetched 2026-09-15]]
