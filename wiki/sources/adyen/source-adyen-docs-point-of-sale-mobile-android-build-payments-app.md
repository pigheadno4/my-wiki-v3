---
title: "Adyen Android Payments app build guide"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/mobile-android/build/payments-app"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/mobile-android/build/payments-app/2026-12-27.md"
  - "adyen/docs/point-of-sale/mobile-android/build/payments-app/2026-09-15.md"
tags: [adyen, point-of-sale, mobile-pos, android, payments-app, tap-to-pay, terminal-api]
---

## Overview

The 2026-12-27 guide connects an installed or browser-based Terminal API POS app to the separate Adyen Payments app through Android App Links for Tap to Pay without integrating the POS Mobile SDK. It requires an Android NFC mobile device that is not a payment terminal, app-specific credentials and Support enablement. Web POS also requires short-response enablement and HTTPS with TLS 1.2 or higher (lines 19–44).

## Key takeaways

Replace deprecated www.adyen.com App Link bases promptly with the test CDN base or one live regional base nearest the devices (lines 52–74).

Board each installation. The POS app checks status and finishes boarding through App Links. The backend authenticates the installation by POSTing the request token to the merchant or store Payments app API endpoint. The resulting one-time token lasts one hour. Check for errors before accepting boarded=true at finish (lines 76–100, 124–135, 153–199, 210–225, 254–266).

Use the installation ID as MessageHeader.POIID and send encrypted, Base64URL-encoded transactions through the /nexo App Link. From app version 1.11.1, an active payment blocks new payment and refund requests without automatic retry (lines 265, 288–299, 411–424, 454).

Send pending transactions before reboarding. The app retains existing boarding until token validation. From version 1.11.1, an active payment or unconfirmed payment status prevents reboarding (lines 559–565). Revoke defective, stolen or retired devices’ app instances by API. Failed authenticity verification triggers automatic revocation and requires fresh boarding (lines 671–699, 738–750).

> [!warning] Contradiction
> Conflict between the 2026-09-15 guide, which said starting reboarding immediately removed the previous association, suspended payments until completion and required restarting after any error (lines 522–535), and the 2026-12-27 guide, which requires the app to send pending transactions first and retain existing boarding until it validates the new token. The app then replaces the boarding and clears the old SDK session only if the merchant account or store changes. Restart if reboarding fails after session clearance (lines 559–565).
>
> September instructed the POS app to accept boarded=true at finish and Base64-decode reboarding initiation data. December requires checking error first at both stages. From Payments app version 1.11.1, an active payment or unconfirmed payment status causes rejection while preserving the existing boarding. Initiation error 01_010 yields no boardingRequestToken. Finish error 02_023 requires restarting the full flow with a fresh boardingToken after any payment finishes. Neither rejection establishes a successful switch. December describes unpadded Base64URL data, a Boolean reboarding flag and omission of merchantStoreCode for merchant-account-level boarding (2026-09-15 lines 228–239, 574–603 and 2026-12-27 lines 254–280, 563, 615–669).
>
> The 2026-12-27 capture first labels the old test and live Android App Link bases deprecated and requires prompt migration to environment-specific CDN bases while reporting temporary continued operation. The /boarded, /board and /nexo paths and live Management API host remain unchanged. No shutdown date or operation deprecation is established (2026-09-15 lines 67–74, 188–199, 378–389, 660–667 and 2026-12-27 lines 52–74, 726–736). December adds version 1.11.1 rejection and recovery guidance for concurrent payment and refund requests. The 30-second shopper-presentation timeout remains unchanged (2026-09-15 lines 414–424 and 2026-12-27 lines 449–461).
>
> The 2026-10-14 wiki detail locator incorrectly grouped installation authentication with boarding App Links. Both captures specify that the POS app checks status and finishes boarding through Android App Links, while the backend authenticates the installation by POSTing boardingRequestToken to the merchant-account or store Payments app API endpoint (2026-09-15 lines 54–74, 127–164, 184–199 and 2026-12-27 lines 80–100, 153–190, 210–225).
>
> The 2026-10-14 wiki also incorrectly called the browser full-result URL optional. Both captures describe a returned URL field that is empty on cancellation. Fetching the full response by GET is optional (2026-09-15 lines 461–471, 518 and 2026-12-27 lines 498–508, 555). Both limitations rows refer readers to a separate support catalog for countries, payment methods and functionality (2026-09-15 line 32 and 2026-12-27 line 34).

## Related

- [[adyen]] · [[adyen-mobile-pos]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This dated Adyen guide builds the **Android Payments app** route for Tap to Pay on an Android mobile device without integrating the POS Mobile SDK. A merchant POS app, installed on the device or browser-based, uses Terminal API messages and Android App Links to a separate Adyen Payments app. This is distinct from the POS Mobile SDK Tap to Pay route, a paired card-reader route, apps deployed to Adyen Android payment terminals, and online Android Checkout SDK flows. See [[adyen-mobile-pos]] for the mobile solution map and [[adyen-terminal-api]] for the message family.

### Key takeaways · 2026-09-15

- The POS app must integrate Terminal API. The guide requires an Adyen Payments app API key with client key and app role, Support enablement, and an Android COTS device with NFC that is **not** a payment terminal. It sends country/region, method and feature limits to the separate support catalog and hardware/software details to Android system requirements; this snapshot does not establish present eligibility. For a web POS app, the guide also calls for Support-enabled short browser responses and an HTTPS server with TLS 1.2 or higher. See raw § Requirements (lines 23–36).
- Each installed device's Payments app must be boarded. The POS app checks boarding through an App Link; its back end exchanges a `boardingRequestToken` for a one-time `boardingToken` (one-hour validity), bound to the app instance and device; the POS app finishes via an App Link and retains the resulting `installationId`. The merchant-account or store boarding-token endpoint determines where its transactions route; `storeId` differs from a store reference. See raw § 1, especially lines 50–61, 127–173 and 184–239.
- For a transaction, set Terminal API `MessageHeader.POIID` to that `installationId`, encrypt the request with a shared key as for local Terminal API communication, Base64URL-encode it, and send it through the Payments app `/nexo` App Link. The guide says **never call a transaction endpoint directly** for this app route. A device POS app receives an encrypted full Terminal API response and decrypts it; a browser POS app receives an encrypted short result and optional full-result URL. The 30-second shopper-presentation timeout requires a new request. See raw § 2 (lines 247–264, 376–437, 459–518).
- Starting reboarding immediately breaks the prior merchant/store association; that app-device combination cannot take payments until reboarding completes, and a reboarding error requires restarting the flow. Revoke the `installationId` by API when a device is defective, stolen or retired; the guide also describes **Settings → Unregister**. A failed app-instance verification automatically revokes it and requires boarding again. See raw §§ Reboard, Revoke app instance, Verify app instance (lines 520–535, 605–633, 669–681).
- Test and live are separate Payments app packages, API credentials, Management API hosts and App Link bases. The guide's go-live steps require a live account/Customer Area access, a live key with the app role, the live app, enablement and URL changes. Its test-card instructions are test-environment guidance, not evidence of successful execution. See raw §§ Test your solution and Go live (lines 635–667).

### Detail locators · 2026-09-15

- Raw § 1.1–1.3: status, authentication and finish-boarding App Links, token/ID fields, test URLs and Kotlin examples (lines 63–245).
- Raw § 2: request types, local-protection reference, encryption sample, App Link shape, full and short response decryption examples (lines 247–518).
- Raw §§ Reboard, Revoke app instance and Verify app instance: destructive association change, API/UI revocation and failed-verification consequence (lines 520–633, 669–681).

### Related · 2026-09-15

- [[adyen-mobile-pos]] — Android mobile solution map and sibling SDK or reader routes.
- [[adyen-terminal-api]] — in-person message structure and encryption context.
- [[adyen-mobile-card-readers]] — separate paired-reader route.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/mobile-android/build/payments-app/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/mobile-android/build/payments-app/2026-09-15|Android Payments app guide, fetched 2026-09-15]]
