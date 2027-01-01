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

For browser-based 3DS2, include complete browserInfo in the initial /authorise request. It is unnecessary on /authorise3ds2. After fingerprinting, send threeDS2Token and threeDS2RequestData.threeDSCompInd. After the shopper completes the challenge, send threeDS2Token and threeDS2Result from the final CRes (lines 81, 236, 257, 272).

The introduction requires both token and result, yet the table marks both No. The app example includes a token and fingerprint indicator without a result. It does not establish a sufficient payload (lines 7, 257, 272, 277–294).

Required properties include amount with currency and value in minor units, merchantAccount and reference. The optional threeDS2RequestData object marks deviceChannel required. Billing address and channel-specific requirements appear at lines 74–90, 182–236 (also lines 49–51, 130, 158).

ThreeDSAuthenticationOnly is spelled threeDSAuthenticationOnly and defaults to false. True requests authentication without payment authorisation. HTTP 200 confirms request success. Check resultCode for authentication, further action, authorisation or failure (lines 273, 297–318).

> [!warning] Contradiction
> Conflict between the earlier wiki's broad web requirement and the December continuation instructions. The 2026-09-15 capture at line 81 required full browserInfo for web 3DS generally and advised mobile apps to include userAgent and acceptHeader to signal redirect support. The October 30 wiki summary overstated what this established for POST /authorise3ds2 by leaving the request stage unqualified. September did not distinguish initiation from continuation. On 2026-12-27, line 81 explicitly requires complete browserInfo on the initiating browser-based /authorise request and says it is unnecessary on /authorise3ds2. It specifies threeDS2Token plus threeDS2RequestData.threeDSCompInd after fingerprinting and threeDS2Token plus threeDS2Result after the shopper completes the challenge. The former mobile wording is absent, which does not establish withdrawal of redirect support.
>
> In both captures, lines 7, 81–90, 236, 257, 272 and 277–294 leave an apparent discrepancy between the introduction requiring both token and result, the No markers and the app example without a result. December distinguishes the stages without changing the markers or example. Both dates retain the inactive v68 test route, migration guidance, field types, enums, response schemas and examples (lines 5–18, 22–80, 82–275, 277–427). Line 273 adds spacing before the unchanged false default. These edits establish no deployment date or runtime validation change.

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
