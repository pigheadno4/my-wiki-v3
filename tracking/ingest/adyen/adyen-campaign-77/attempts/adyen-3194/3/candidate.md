---
title: "Adyen Payment API POST /authorise3ds2 (captured v68)"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Payment/latest/post/authorise3ds2"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Payment/latest/post/authorise3ds2/2026-12-27.md"
  - "adyen/api-explorer/Payment/latest/post/authorise3ds2/2026-09-15.md"
tags: [adyen, payment-api, classic-api, 3ds2, authorisation]
---

## Overview

The December 27, 2026 Payment API v68 test reference describes POST /authorise3ds2 for continuing 3DS2 payments and completing authorisation after authentication. The endpoint is inactive and unsupported for new integrations. Adyen directs new integrations to Checkout API /payments/details and existing users to contact Adyen and migrate (lines 5–18).

## Key takeaways

Browser-based 3DS2 requires complete browserInfo on the initiating /authorise request. It is unnecessary on /authorise3ds2. After fingerprinting, send the threeDS2Token returned by /authorise with threeDS2RequestData.threeDSCompInd. After the shopper completes the challenge, send the token from /authorise with threeDS2Result from the final CRes (lines 81, 236, 257, 272).

The table marks threeDS2RequestData and its threeDSCompInd field No despite the fingerprint instruction. Within that object, deviceChannel is marked Yes (lines 81, 182, 206, 236). The introduction requires token and result, but both rows say No. The app example omits the result and several app-required fields. It cannot establish a sufficient payload (lines 7, 225–227, 257, 272, 277–294).

Required properties include amount with currency and value in minor units, merchantAccount and reference. Browser and mobile 3DS2 require billingAddress (lines 49–51, 74–80, 130, 158).

ThreeDS2 authentication alone requires threeDSAuthenticationOnly=true. Its default is false. HTTP 200 confirms request success. The resultCode distinguishes authentication, further action, authorisation and failure (lines 273, 297–318).

> [!warning] Contradiction
> Conflict between the earlier wiki’s unqualified web requirement and December’s continuation instructions. The 2026-09-15 capture at line 81 required full browserInfo for web 3DS generally. For mobile app integrations, it instructed you to include userAgent and acceptHeader to indicate that your integration can support a redirect if a payment is routed to 3DS2 redirect. It did not specify which component supplies those fields. The 2026-10-30 wiki summary overstated what September established for POST /authorise3ds2 by leaving the request stage unqualified. September did not expressly require resending browserInfo on every continuation. On 2026-12-27, line 81 requires complete browserInfo on the initiating browser-based /authorise request and says it is unnecessary on /authorise3ds2. After fingerprinting, send the token from /authorise with threeDS2RequestData.threeDSCompInd. After the shopper completes the challenge, send the token from /authorise with threeDS2Result from the final CRes (2026-12-27, lines 81, 236, 257, 272). The former mobile instruction is absent, which does not establish withdrawal of redirect support.
>
> Both captures retain the introductory requirement for token and result, their No markers and the app example showing a token and fingerprint indicator without a result. The table still marks threeDS2RequestData and threeDSCompInd No and nested deviceChannel Yes. December’s fingerprint instruction qualifies those markers (2026-09-15 and 2026-12-27, lines 7, 81, 182, 206, 236, 257, 272, 277–294).
>
> Both dates retain the inactive v68 test operation, migration guidance, field types, enums, required markers, defaults, response schemas and examples (2026-09-15 and 2026-12-27, lines 5–18, 22–80, 82–275, 277–427). Line 273 adds spacing before the unchanged false default. The revisions establish no deployment date or runtime validation change.

## Related

- [[adyen]] · [[adyen-3d-secure]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This captured [[adyen]] **Payment API** reference describes `POST /authorise3ds2` for completing payment authorisation after an authenticated 3D Secure 2 session. The listed server is `https://pal-test.adyen.com/pal/servlet/Payment/v68`. The endpoint is marked inactive and unsupported for new integrations; the page directs new integrations to Checkout API `/payments/details` and existing users to migrate. This Payment API contract must not be read as the Checkout endpoint's schema. See [[adyen-3d-secure]].

### Key takeaways · 2026-09-15

- Introductory prose says the endpoint must receive both `threeDS2Token` and `threeDS2Result`, but the request table marks each `No`, and the supplied request example contains the token without a result. Preserve this inconsistency; do not infer a universally sufficient request from the example or silently treat the table as overriding the prose.
- The request table marks `amount`, `merchantAccount`, and `reference` required. Inside `amount`, `currency` and `value` are required. The `threeDS2RequestData.deviceChannel` nested field is marked required if that object is supplied; app, browser, Visa/JCB, recurring, and authentication-only routes carry further conditional fields in the table. `billingAddress` is described as required for 3DS2 browser and mobile implementations, while `browserInfo` is required for web 3DS integrations.
- `threeDSAuthenticationOnly=true` means authentication without payment authorisation. A `200` response is an API success, while `resultCode` distinguishes `AuthenticationFinished`, `Authorised`, `ChallengeShopper`, `IdentifyShopper`, `Pending`, `Received`, `Refused`, and other outcomes. `Authorised` is an authorisation state, not evidence of capture or settlement. `pspReference` identifies the Adyen transaction/request; `refusalReason` applies to refusals or errors.
- The page documents HTTP 400, 401, 403, 422, and 500 error schemas and examples for 400, 401, and 500. Those examples do not exhaust failure behavior. The inactive status and test v68 server bound this captured reference; `latest` in the URL does not establish current support or live execution.

### Detail locators · 2026-09-15

- Purpose, inactive/migration warning, and server: raw lines 5–18.
- Request body and conditional 3DS fields: raw lines 22–275; request example: lines 277–294.
- `200` response and result codes: raw lines 295–318. HTTP error schemas and examples: lines 321–427.

## Raw Sources

- [[raw/adyen/api-explorer/Payment/latest/post/authorise3ds2/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Payment/latest/post/authorise3ds2/2026-09-15|Payment API Explorer POST /authorise3ds2 capture]]
