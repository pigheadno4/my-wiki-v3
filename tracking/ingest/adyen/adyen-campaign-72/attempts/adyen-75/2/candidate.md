---
title: "Manage devices registered for SCA | Adyen Business accounts"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/business-accounts/manage-sca-devices"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/business-accounts/manage-sca-devices/2026-12-27.md"
  - "adyen/docs/business-accounts/manage-sca-devices/2026-09-15.md"
tags: [adyen, business-accounts, sca, registered-devices, payment-instruments]
---

## Overview

The 2026-12-27 Adyen Business Accounts guide distinguishes recommended SCA device management from deprecated registeredDevices operations. It requires an Adyen for Platforms integration supporting business accounts, the Bank SCA Webservice Role on the API credential, an SCA-compatible operating system or browser and the installed Authentication SDK. A registered device needs an association before authentication (lines 21–45).

## Key takeaways

In the recommended flow, the server must submit the first POST /scaDevices/{deviceId}/scaAssociations within three minutes of registration. Missing that deadline causes the request to fail and orphans the device, requiring registration again. Later associations are exempt. Send up to five entities per request, each with type paymentInstrument and an id. A device can serve unlimited accounts. All associations in a request must succeed together. The response reports active associations (lines 47–105).

Server GET /scaAssociations requires entityType=paymentInstrument, entityId, pageNumber and pageSize of 1–10. It returns device details and association status (lines 716–748).

Each account permits one device at a time. Associating a replacement automatically supersedes the existing link. Contact Adyen if automatic replacement is unwanted. The previous device remains registered for its other accounts (lines 47, 983–987).

DELETE /scaDevices/{deviceId} removes every association and disables authentication with that device across those accounts. Success returns HTTP 204 without content. Deprecated DELETE /registeredDevices/{id} removes one account link per request (lines 989–1009, 1148–1190).

> [!warning] Contradiction
> Conflict over replacing an existing device is resolved by endpoint. On 2026-09-15, POST /registeredDevices/{deviceId}/associations could return 422 for an already linked instrument, requiring existing links to be cleared before retrying (lines 260–266, 841–865). On 2026-12-27 that remedy applies to the deprecated flow (lines 107–113, 653–677). The recommended flow automatically replaces the association without prior removal and directs platforms that want to avoid automatic replacement to contact Adyen (lines 43–51, 981–987). Both captures specify one device per instrument and up to five instruments per association request. December explicitly allows unlimited instruments per device, introduces a three-minute deadline for the first association and requires the entire recommended batch to succeed (lines 47–62, 105). September documents per-account deletion without a deprecation label (lines 904–922, 1075). December labels that operation Deprecated alongside recommended device-wide deletion (lines 989–1009, 1148–1190). Neither capture establishes the effective date of API deprecation. December's deprecated DELETE example at lines 1183–1188 omits the required paymentInstrumentId query parameter specified at lines 1009 and 1179. The deprecated GET examples still include registration calls, but December's C# example now lists devices (September lines 58–220, December lines 796–937). The WebAuthn example is unchanged (2026-09-15 line 549, 2026-12-27 line 383). A timeout alone does not establish explicit user cancellation.

## Related

- [[adyen]] · [[adyen-business-accounts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2022-11-30-modified Business Accounts guide, captured 2026-09-15, explains how to list registered SCA devices, associate further payment instruments with a device, and deregister a device from a particular business account. It assumes prior device registration and requires the Bank SCA Webservice Role on the API credential. It describes Configuration API and Authentication SDK steps, not current eligibility or a completed authentication for any user. See [[adyen]], [[adyen-business-accounts]] and [[source-adyen-docs-business-accounts-manage-access]].

### Key takeaways · 2026-09-15

- **List:** GET /registeredDevices uses a required paymentInstrumentId to list SCA devices for the specified business account, with pageSize and zero-based pageNumber options. The response identifies the registered device, name, associated payment instrument ID and type; the table includes ios, android and browser, despite the page's mobile-device description.
- **Associate:** After registration, the server POSTs /registeredDevices/{deviceId}/associations with up to five payment instrument IDs in one request. A payment instrument can be linked to only one device. Pass the returned sdkInput to the client Authentication SDK; after a user challenge, send its sdkOutput to the server and PATCH the same device ID with the same instrument IDs and type PaymentInstrument. A successful PATCH returns instrument IDs; the guide directs a subsequent GET for each instrument to verify association.
- **Failures and lifecycle:** The documented 422 'Device limit reached' case means at least one requested payment instrument is already linked to a device; the guide says to inspect and deregister existing links before retrying. A 422 'Challenge not found' usually indicates a client-device/challenge versus PATCH device-ID mismatch or sdkOutput from the wrong device. Client authenticate() cancellation can yield NotAllowedError; the guide allows retry with the same sdkInput in the same session.
- **Deregister:** DELETE /registeredDevices/{id} takes the device ID and required paymentInstrumentId to remove that device's association with the specified business account. For a device associated with multiple business accounts, the guide requires a separate request per account; a 204 empty response indicates success. This is a consequential removal of an authentication association, so confirm the intended account/device pairing before invoking it.

### Detail locators · 2026-09-15

- Scope, prerequisite role and list parameters: pinned raw lines 15–45; list response fields and sample: lines 222–258. The GET section's language-specific SDK snippets at lines 58–220 instead invoke initiateRegistrationOfScaDevice, so use its GET prose/curl rather than those snippets for this operation.
- Association limit and POST initiation: pinned raw lines 260–287; sdkInput/client authentication and server PATCH: lines 474–579; PATCH success and verification: lines 817–833.
- Association errors and retry guidance: pinned raw lines 835–902.
- Deregistration purpose, account-by-account scope, required path/query parameters and 204 response: pinned raw lines 904–1075. The curl header at lines 930–932 appears malformed; it is not a safe copy/paste template.

### Related · 2026-09-15

- [[adyen-business-accounts]] — Business Accounts concept and reciprocal source route.
- [[source-adyen-docs-business-accounts-manage-access]] — API credential role context.

## Raw Sources

- [[raw/adyen/docs/business-accounts/manage-sca-devices/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/business-accounts/manage-sca-devices/2026-09-15|Manage SCA devices guide, captured 2026-09-15]]
