---
title: "Adyen Issuing: manage SCA registered devices"
type: source
date_ingested: 2026-10-20
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/3d-secure/oob-auth-sdk/manage-devices"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/issuing/3d-secure/oob-auth-sdk/manage-devices/2026-12-27.md"
  - "adyen/docs/issuing/3d-secure/oob-auth-sdk/manage-devices/2026-09-15.md"
tags: [adyen, issuing, sca, devices, 3d-secure]
---

## Overview

The 2026-12-27 Adyen Issuing guide recommends associating a registered SCA device with the legal entity representing an authorized payment instrument user. The device can authenticate payments for all issued cards authorized for that entity. Prerequisites include an Issuing integration, an API credential with the Bank SCA Webservice Role, an SCA-compatible device OS and the installed Authentication SDK (lines 28–45).

## Key takeaways

The server must submit the first POST /scaDevices/{deviceId}/scaAssociations within three minutes of registration. Missing that deadline causes the request to fail and orphans the device, requiring registration again. Later associations are exempt. Supply up to five entities per request, each with type legalEntity and its ID. All must succeed together. The response reports active associations (lines 51–105).

A device can serve unlimited legal entities. Each entity can have one device at a time. A new association automatically replaces its previous device by default. Contact Adyen to avoid automatic replacement. The previous device remains registered for other linked entities (lines 47–49, 1144–1150).

GET /scaAssociations requires entityType=legalEntity, entityId, pageNumber and pageSize of 1–10 (lines 831–857). DELETE /scaDevices/{deviceId} removes all the device’s legal-entity associations and prevents further authentication for those entities. HTTP 204 confirms deletion (lines 1331–1348).

> [!warning] Contradiction
> Conflict within the 2026-12-27 deprecated deletion guidance affects request construction. Lines 1152–1183 and 1352–1356 require paymentInstrumentId for each instrument, but the final curl example at lines 1360–1365 omits it. Lines 1352–1356 also call the instrument a business account, whereas the 2026-09-15 guide explicitly identified the card and included its query parameter (lines 900–928). Do not infer that the deprecated call deletes every association or that the business-account wording changes Issuing scope.
> 
> On 2026-09-15 the guide covered card lookup, authenticated payment-instrument association and per-card deregistration (lines 19–41, 256–262, 470–484, 559–567, 813, 900–918). On 2026-12-27 those paths appear under Deprecated (lines 107–113, 354–368, 449–457, 738, 884–900, 1152–1172). The recommended legal-entity flow adds a first-association deadline, automatic replacement, all-or-nothing batches, entity lookup and device-wide deletion (lines 43–105, 831–857, 1144–1150, 1331–1348). The Bank SCA Webservice Role remains required, and December explicitly lists integration, OS and SDK prerequisites (2026-09-15 lines 25–29, 2026-12-27 lines 28–37).
> 
> The deprecated GET library examples still initiate registration despite the GET prose and curl (2026-09-15 lines 37–72, 2026-12-27 lines 886–928). Both WebAuthn examples allow a timeout or disallowed operation. The troubleshooting passages describe user cancellation as one case and permit same-session sdkInput reuse on retry (2026-09-15 lines 545, 890–898, 2026-12-27 lines 435, 815–823). A timeout alone does not establish an explicit Cancel action.

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's Issuing guide (last modified 2022-11-30; captured 2026-09-15) describes how to look up a card's registered SCA device, associate further card payment instruments with an already registered device, and deregister a device from a specific card. These are Balance Platform Configuration API and client authentication steps for issuer-side SCA device management, not evidence of a completed card payment. The API credential needs the **Bank SCA Webservice Role**.

### Key takeaways · 2026-09-15

- Look up devices with `GET /registeredDevices?paymentInstrumentId=<card ID>`; the response includes device ID, name, card payment instrument ID and type. The guide's GET prose and curl example conflict with its language-library snippets, which invoke registration methods. Follow the endpoint-level guide and verify library calls against the relevant SDK/API version.
- A previously registered device can authenticate multiple card payment instruments. Each payment instrument can be linked to only one device; the guide allows up to five payment instrument IDs **per association request**, not a five-card device maximum.
- To associate cards, the server POSTs `/registeredDevices/{deviceId}/associations` with `ids` and `type: PaymentInstrument`; it sends the returned encoded `sdkInput` to the client for `authenticate()`. The client returns `sdkOutput` to the server, which PATCHes the same device's association with the same IDs, `type`, and `strongCustomerAuthentication.sdkOutput`. The SDK's challenge result alone is not proof of completed association; the guide says to check each card's registered devices after a successful API response.
- For a card already linked to a device, the POST may return 422 “Device limit reached”; get and deregister existing card associations before retrying. A 422 “Challenge not found” usually means the client challenge device and PATCH device ID differ. Client `NotAllowedError` may follow cancellation; the guide allows the same `sdkInput` for retry in the same session.
- Deregistration uses `DELETE /registeredDevices/{id}` with the target card's `paymentInstrumentId` query parameter. For a device linked to multiple cards, make a separate request for each; the guide treats HTTP 204 with no content as success.

### Detail locators · 2026-09-15

- Role, lookup parameter and response fields: raw lines 25–41 and 218–254.
- Association limits and server POST: raw lines 256–262; encoded challenge/client flow: 470–567; verification after PATCH: 813–829.
- Association failure examples and remedies: raw lines 831–898.
- Per-card DELETE parameters and success response: raw lines 900–918 and 1071. Curl and SDK snippets show test environment and version-specific examples; inspect the raw before using them.

### Related · 2026-09-15

- [[adyen]] — provider context.

- [[adyen-issuing]] — Issuing concept and source route.
- [[source-adyen-docs-issuing-3d-secure-oob-auth-sdk]] — OOB Authentication SDK overview.
- [[source-adyen-docs-issuing-3d-secure-oob-auth-sdk-install-sdk-mobile]] — SDK installation prerequisites.
- [[source-adyen-docs-issuing-manage-access-webservice-roles]] — API credential role catalogue.

## Raw Sources

- [[raw/adyen/docs/issuing/3d-secure/oob-auth-sdk/manage-devices/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/issuing/3d-secure/oob-auth-sdk/manage-devices/2026-09-15|Adyen manage SCA registered devices guide, captured 2026-09-15]]
