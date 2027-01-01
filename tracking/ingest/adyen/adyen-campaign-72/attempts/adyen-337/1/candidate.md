---
title: "Adyen Issuing: Register a mobile SCA device"
type: source
date_ingested: 2026-10-20
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/3d-secure/oob-auth-sdk/register-devices"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/issuing/3d-secure/oob-auth-sdk/register-devices/2026-12-27.md"
  - "adyen/docs/issuing/3d-secure/oob-auth-sdk/register-devices/2026-09-15.md"
tags: [adyen, issuing, 3d-secure, sca, authentication-sdk, devices]
---

## Overview

The 2026-12-27 Adyen Issuing guide covers iOS and Android device registration for out-of-band (OOB) Strong Customer Authentication (SCA). It requires OOB for users in the EEA and UK. Register each device separately. The recommended flow separates registration from entity association and subsequent payment authentication (lines 19–29, 116, 562–564, 582–596).

## Key takeaways

An Issuing integration, Bank SCA Webservice Role, installed Authentication SDK and SCA-capable OS are required. Contact Adyen Support for eligibility configuration. Before any SCA task, check device eligibility using Android checkAvailability() or iOS checkSupport() and send successful sdkOutput to the server (lines 31–112).

The recommended server POST /scaDevices takes top-level eligibility sdkOutput and optional name. Retain scaDevice.id and pass sdkInput to the SDK after client-side cardholder 2FA. Send successful registration sdkOutput to the server. Android distinguishes cancellation and errors from success (lines 120–170, 463–516).

PATCH /scaDevices/{deviceId} with top-level registration sdkOutput. Verify scaDevice.id, name and type. Submit the first association request within three minutes of registration. Repeat registration is discouraged (lines 522–564).

The deprecated /registeredDevices POST and PATCH use paymentInstrumentId and strongCustomerAuthentication.sdkOutput. Verify final PATCH success is true for card linkage. This variant prohibits repeat registration but allows additional card associations (lines 172–199, 445–461, 566–580).

> [!warning] Contradiction
> Conflict over repeat registration depends on the API variant. On 2026-09-15, lines 105–119 and 658–662 limited registration to one device per card, warned that a replacement deregistered the previous device and prohibited registering a device twice. On 2026-12-27, lines 114–127 and 522–564 direct separate registration for each device, discourage repeat registration on the recommended /scaDevices route and require submission of the first association request within three minutes of registration. Lines 566–580 retain the prohibition for deprecated /registeredDevices. December does not establish whether multiple devices can share a card or whether replacement still deregisters the previous device.
> 
> The 2026-09-15 guide described registration as a prerequisite for OOB and used card-specific /registeredDevices throughout (lines 17–39, 105–119, 348–363, 419–429, 658–662). The 2026-12-27 guide explicitly requires OOB in the EEA and UK, an Issuing integration and an eligibility check before any SCA task (lines 19–46). Its recommended POST and PATCH use top-level sdkOutput and return scaDevice details. The deprecated route retains the card ID, nested output and final success check (lines 120–168, 172–182, 445–461, 522–580). Both captures require Adyen configuration, the credential role, SDK and OS support, client-side 2FA and server finalization (2026-09-15 lines 30–39, 366–429, 658–660 and 2026-12-27 lines 31–46, 463–528, 566–578).

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2023-modified, 2026-09-15-captured Issuing-path guide registers an iOS or Android cardholder device for out-of-band Strong Customer Authentication (SCA) with Adyen's Authentication SDK. Registration binds a device to an Adyen-issued card identified by `paymentInstrumentId`; it is separate from authenticating a later card transaction and from payment authorisation. See [[adyen-issuing]] and [[adyen]].

### Key takeaways · 2026-09-15

- Before registration, the device OS must support SCA, the Authentication SDK must be installed, and the server API credential needs **Bank SCA Webservice Role**. Checking SCA eligibility additionally requires configuration by Adyen through its Support Team. The companion [[source-adyen-docs-issuing-3d-secure-oob-auth-sdk-install-sdk-mobile|installation guide]] labels its supported integration type **Adyen for Platforms** despite this page's Issuing path; these snapshots alone do not establish eligibility for an Issuing-only setup.
- The client checks device availability (`checkAvailability()` on Android; `checkSupport()` on iOS) and sends the resulting `sdkOutput` to the server. The server initiates registration with Balance Platform POST `/registeredDevices`, supplying the card's `paymentInstrumentId` and `strongCustomerAuthentication.sdkOutput`. The response provides `sdkInput` for the SDK and a registered-device `id` (prefix `BSDR` or `RD`) for finalization. The example endpoint is `bcl/v2` in the test environment.
- The client app authenticates the cardholder with two factors, passes `sdkInput` into SDK registration, and returns the successful SDK's Base64-encoded `sdkOutput` to the server. Android examples expose cancellation, unexpected error and authentication-error branches; the iOS example notes DeviceCheck, device biometric/passcode access and an `NSFaceIDUsageDescription` setting for Face ID.
- The server finalizes with PATCH `/registeredDevices/{id}`, the same card `paymentInstrumentId`, and the SDK registration `sdkOutput`. Verify `success: true` in the final response. Only then does the guide describe the registered device ID as connected to the payment instrument and listed by GET `/registeredDevices`; an initiation response example showing `success: true` does not replace finalization.
- Registration is one-off. Only **one device per payment instrument** can be registered; registering a new one for that card deregisters the previous device. A registered device can later be associated with multiple payment instruments through a separate association API, while the guide says the device cannot be registered more than once. Neither registration nor later SCA authentication establishes a card payment outcome.

### Detail locators · 2026-09-15

- Pinned raw lines 17–35: purpose, four-step sequence, OS/SDK/role prerequisites; lines 37–39: Adyen-side eligibility configuration.
- Pinned raw lines 41–103: Android/iOS availability checks and client-to-server `sdkOutput`; lines 105–120: replacement limit, server POST and required request fields.
- Pinned raw lines 125–346: test `bcl/v2` and language-specific request examples with pinned SDK/library versions; lines 348–363: initiation response `sdkInput`, device ID and illustrative `success`.
- Pinned raw lines 366–417: cardholder 2FA, SDK registration, Android result branches and iOS device behavior; lines 419–445: final PATCH request.
- Pinned raw lines 448–656: versioned finalization examples; lines 658–662: check final response, resulting association and one-time registration boundary. Companion installation raw lines 29–35 contain the integration-type qualification.

### Related · 2026-09-15

- [[source-adyen-docs-issuing-3d-secure-oob-auth-sdk]] — OOB Authentication SDK overview.
- [[source-adyen-docs-issuing-3d-secure-oob-auth-sdk-install-sdk-mobile]] — installation and Adyen for Platforms integration-type qualification.
- [[adyen-issuing]] — Issuing resource and payment boundary.

## Raw Sources

- [[raw/adyen/docs/issuing/3d-secure/oob-auth-sdk/register-devices/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/issuing/3d-secure/oob-auth-sdk/register-devices/2026-09-15|Adyen mobile SCA device-registration guide, captured 2026-09-15]]
