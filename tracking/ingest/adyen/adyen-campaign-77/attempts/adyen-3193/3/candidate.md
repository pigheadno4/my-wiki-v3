---
title: "Adyen Classic Payment API POST /authorise3d — complete 3DS authorisation"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Payment/latest/post/authorise3d"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Payment/latest/post/authorise3d/2026-12-27.md"
  - "adyen/api-explorer/Payment/latest/post/authorise3d/2026-09-15.md"
tags: [adyen, classic-payment-api, 3d-secure, authorisation, migration]
---

## Overview

The December 27, 2026 Classic Payment API v68 test reference describes POST /authorise3d as continuing a 3D Secure 1 payment to complete authorisation after authentication. Adyen marks the endpoint inactive and unsupported for new integrations. New integrations should use Checkout API /payments/details. If you already use this endpoint, contact your Adyen representative and migrate to Checkout (lines 5–18, 81).

## Key takeaways

The request table requires three top-level strings, the issuer’s payment session identifier md and PaRes value paResponse, plus merchantAccount. The example also supplies shopperIP (lines 130–131, 152, 263–273).

You need not include browserInfo in /authorise3d. To initiate browser-based 3DS2, include complete browserInfo in the initial /authorise request. The table retains nested browser requirements and 3DS2 authentication-only fields despite explicitly excluding 3DS2 initiation here (lines 81–90, 184–208, 259).

HTTP 200 confirms request success. The optional resultCode distinguishes Authorised from partial authorisation, refusal, further action, pending and authentication-only outcomes. Authorisation alone does not establish capture or settlement. For SecurePlus, do not redirect the shopper to issuerUrl. If paRequest is CUPSecurePlus-CollectSMSVerificationCode, collect an SMS code from the shopper and pass it in the request spelled /authorise3D in that row (lines 276–297). Error schemas cover 400, 401, 403, 422 and 500 (lines 300–367).

> [!warning] Contradiction
> Conflict. The 2026-10-30 wiki summary repeated the general web 3DS browser information requirement without distinguishing request stages. On 2026-09-15, line 81 marked browserInfo optional but described the full object as required for web 3DS. It did not establish that browserInfo had to be resent on /authorise3d. For mobile app integrations, it instructed you to include userAgent and acceptHeader to indicate redirect support if a payment was routed to 3DS2 redirect. On 2026-12-27, line 81 explicitly says /authorise3d continues 3DS1, does not initiate 3DS2 and needs no browserInfo. Complete browserInfo belongs in the initial /authorise request for browser-based 3DS2.
>
> The 2026-10-30 wiki summary stated without qualification that threeDSAuthenticationOnly=true requests 3DS2 authentication without payment authorisation. It separately noted that threeDS2RequestData.authenticationOnly has its own conditional description. The implication that the top-level flag establishes an available 3DS2 initiation flow on /authorise3d went beyond the September evidence. The 2026-09-15 operation description establishes completion after authentication (line 7). Both captures describe the nested flag’s effect if true and the top-level flag as required to trigger authentication-only processing, with a default of false (2026-09-15 and 2026-12-27, lines 206, 259). The wiki identifies a tension between those retained descriptions and the explicit exclusion of 3DS2 initiation on 2026-12-27 (line 81).
>
> Line 259 adds only spacing before the unchanged false default. Apart from the fetch date at line 2 and the revision at line 81, this is the only textual change. Both captures retain the v68 test server, inactive status, property markers, enums, examples and response definitions (2026-09-15 and 2026-12-27, lines 5–80, 82–258, 260–406). The revision establishes no runtime change or effective date.

## Related

- [[adyen]] · [[adyen-3d-secure]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 API Explorer snapshot describes **Classic Payment API** `POST /authorise3d`, which completes payment authorisation following an authenticated 3D Secure session using issuer-returned `md` and `paResponse`. Its captured server is the **v68 test** Payment endpoint, despite `latest` in the canonical route. Adyen marks this endpoint **inactive** and unsupported for new integrations, routes new integrations to Checkout API `/payments/details`, and directs existing integrations to migrate. See [[adyen-3d-secure]] and [[adyen]].

### Key takeaways · 2026-09-15

- The request-body table marks `md` (issuer-returned payment-session identifier), `paResponse` (issuer-returned PaRes), and `merchantAccount` as required properties. The opening paragraph likewise says the endpoint must receive the two issuer parameters. The example supplies those plus `shopperIP`; an illustrative example is not a complete catalog of conditional requirements.
- Other body fields are marked optional at the top level, but the descriptions add conditions: `billingAddress` for browser/mobile 3DS2, browser information for web 3DS, certain contact/IP fields for Visa/JCB 3DS2 cases, `threeDS2RequestData.deviceChannel` within that object, and app SDK or browser notification fields in their specified 3DS2 scenarios. The long nested schema and its exact conditions remain at the raw locators. Recommendations for risk/account information are not unconditional requirements.
- `threeDSAuthenticationOnly: true` requests 3DS2 authentication without payment authorisation; the similarly named `threeDS2RequestData.authenticationOnly` has its own conditional description. The response's `AuthenticationFinished` and `AuthenticationNotRequired` codes therefore must not be read as authorised payments.
- A `200 Success` means the API request succeeded, not necessarily that the payment was authorised. The optional `resultCode` can describe `Authorised`, refusal/error, partial authorisation, further shopper action, pending or `Received` states, or authentication-only states; `refusalReason` qualifies failures, and `pspReference` identifies the transaction/request. `Authorised` is an authorisation state, not capture or settlement evidence.
- The reference also documents `400`, `401`, `403`, `422`, and `500` error schemas; the response examples are generic for `400`, `401`, and `500`. No successful authorisation example or live execution is established by this snapshot. Its Classic schema must not be transferred to the Checkout `/payments/details` route merely because that route is named as the migration successor.

### Detail locators · 2026-09-15

- Purpose, inactive/new-integration warning, migration route, and v68 test server: raw lines 5–18.
- Required `md`, `merchantAccount`, `paResponse`; 3DS2 address/browser/phone and other conditional request fields: raw lines 22–259, especially 74–90, 130–165, 183–184, 203–229, 259.
- Example body: raw lines 263–273.
- `200` response fields, `pspReference`, `resultCode` alternatives and refusal meaning: raw lines 274–297.
- HTTP error schemas and generic examples: raw lines 300–406.

### Related · 2026-09-15

- Company: [[adyen]]
- Main concept: [[adyen-3d-secure]]
- Classic-to-Checkout migration guide: [[source-adyen-docs-online-payments-upgrade-your-integration-migrate-to-checkout-api]]
- Checkout successor reference: [[source-adyen-api-explorer-checkout-latest-post-payments-details]]

## Raw Sources

- [[raw/adyen/api-explorer/Payment/latest/post/authorise3d/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Payment/latest/post/authorise3d/2026-09-15|Classic Payment API POST /authorise3d (2026-09-15)]]
