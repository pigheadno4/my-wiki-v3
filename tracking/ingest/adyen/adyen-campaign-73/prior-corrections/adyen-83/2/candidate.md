---
title: "Register a device for SCA | Adyen Business Accounts"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/business-accounts/register-sca-devices"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/business-accounts/register-sca-devices/2026-12-27.md"
  - "adyen/docs/business-accounts/register-sca-devices/2026-09-15.md"
tags: [adyen, business-accounts, sca, authentication-sdk, registered-devices]
---

## Overview

The December 27 guide requires platforms to enable Strong Customer Authentication (SCA) for business account users in the EEA and UK. It covers Android, iOS and WebAuthn. The recommended flow separates device registration from entity association (lines 19–28, 47–135, 139, 536–538).

## Key takeaways

The platform needs an Adyen for Platforms integration supporting business accounts, the Bank SCA Webservice Role on its API credential, the Authentication SDK, a supported OS or browser and additional configuration from Adyen Support. Check device eligibility before any SCA task. If the browser does not support SCA, the web SDK method `scaWebauthn.checkAvailability()` throws `SCA_UNAVAILABLE` (lines 30–45, 128–135).

Register each device separately. The server sends the eligibility sdkOutput at the top level in POST /scaDevices, optionally with a name. Retain scaDevice.id and pass sdkInput to the client SDK after authenticating the user with two factors. Successful SDK registration produces a new sdkOutput for the server (lines 139–193, 431–490).

The recommended instructions specify PATCH /scaDevices/{deviceId} with the new top-level sdkOutput, but the TEST curl example uses /registeredDevices/{BSDR1234}. Verify the returned scaDevice.id, name and type. Repeat registration is discouraged. Submit the first association request within three minutes of registration (lines 496–538).

The deprecated /registeredDevices flow requires paymentInstrumentId and nested strongCustomerAuthentication.sdkOutput. Its final PATCH requires success to be true, connects the payment instrument and prohibits repeat registration (lines 195–205, 540–554).

> [!warning] Contradiction
> Conflict — On 2026-09-15, the guide presented only POST /registeredDevices and PATCH /registeredDevices/{id}. Final success connected the payment instrument, repeat registration was prohibited and additional instruments could be associated later (lines 131–145, 374–390, 451–461, 690–694). On 2026-12-27, those rules remain in the deprecated tabs (lines 195–205, 413–429, 540–554). The recommended flow uses POST /scaDevices and specifies PATCH /scaDevices/{deviceId}, although its TEST curl example still targets /registeredDevices/{BSDR1234}. It uses top-level sdkOutput, checks the returned scaDevice, discourages repeat registration and calls for the first entity association request within three minutes of registration (lines 139–193, 496–538). The old prohibition and automatic payment-instrument connection cannot be generalized to that flow. December explicitly states the EEA and UK obligation, the business-account integration prerequisite and the eligibility check before any SCA task. Both captures retain SDK setup, credential role, device support, Adyen configuration, separate registration per device and user 2FA before SDK registration (2026-09-15 lines 17–39, 131–135, 392–449 and 2026-12-27 lines 19–45, 139, 431–490).

## Related

- [[adyen]] · [[adyen-business-accounts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] Business Accounts guide, last modified 2022-11-30 and captured 2026-09-15, describes registering a user's device for Strong Customer Authentication against a business-account payment instrument. It combines client Authentication SDK eligibility/registration with server Balance Platform `registeredDevices` initiation and finalization. The opening description names iOS and Android, while the procedure also includes a WebAuthn browser tab. See [[adyen-business-accounts]].

### Key takeaways · 2026-09-15

- Before registration, confirm the user's OS or browser supports SCA, install the Authentication SDK, give the API credential **Bank SCA Webservice Role**, and obtain the additional configuration from Adyen Support. The client eligibility check yields `sdkOutput`. **Correction for the September capture.** The web SDK method `scaWebauthn.checkAvailability()` throws `SCA_UNAVAILABLE` if the browser lacks SCA support. This dated guide does not establish current device or account eligibility. [Raw: lines 30–39, 41–129]
- Registration is a one-off procedure per device. The server POSTs `/registeredDevices` with the business account's `paymentInstrumentId` and client eligibility `strongCustomerAuthentication.sdkOutput`; the response supplies `sdkInput` and a device `id` beginning `BSDR` or `RD`. The optional device name is an identifying label. The page's sample API calls use TEST and are examples, not proof of registration. [Raw: lines 131–145, 147–162, 374–390]
- The platform performs two-factor authentication of the user, then the client SDK registers using the returned `sdkInput`. After successful registration, the SDK produces `sdkOutput`. The integrating client must send it to the server. Android shows cancellation/error branches; iOS calls out Touch ID, Face ID or device passcode and the Face ID plist description; Web uses WebAuthn. The page does not define a separate consent or permission artifact. [Raw: lines 392–449]
- The server PATCHes `/registeredDevices/{id}` with the device ID, the same business-account `paymentInstrumentId` and SDK output, then checks for response `success: true`. Only after that response does the guide say registration is complete and the device ID connected to the payment instrument; the user can then authenticate for future operations involving it. The guide says a device cannot be registered more than once, but additional payment instruments can later be associated through the separate management flow. [Raw: lines 451–461, 690–694]

### Detail locators · 2026-09-15

- Purpose, sequence and requirements: pinned raw lines 15–39. Android, iOS and Web eligibility checks: lines 41–129.
- POST input and `sdkInput`/device-ID response: lines 131–145 and 374–390. Language-specific TEST examples: lines 147–372.
- 2FA and client SDK registration including cancellation/error branches: lines 392–449. Server PATCH and final success check: lines 451–461 and 690–694.
- Linked device management, transfer SCA and transaction-history SCA routes: lines 696–716.

### Related · 2026-09-15

- [[adyen-business-accounts]] — product and evidence boundary.
- [[source-adyen-docs-business-accounts-manage-sca-devices]] — subsequent device listing, payment-instrument association and deregistration.
- [[source-adyen-docs-business-accounts-sca-for-funds-transfers]] — separate operation authentication; registering a device does not authorize or settle a transfer.

## Raw Sources

- [[raw/adyen/docs/business-accounts/register-sca-devices/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/business-accounts/register-sca-devices/2026-09-15|Register a device for SCA — collected 2026-09-15]]
