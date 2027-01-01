---
title: "Adyen Checkout API v72 POST /verifyShopperTaxIdentification"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Checkout/latest/post/verifyShopperTaxIdentification"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Checkout/latest/post/verifyShopperTaxIdentification/2026-12-27.md"
  - "adyen/api-explorer/Checkout/latest/post/verifyShopperTaxIdentification/2026-11-02.md"
tags: [adyen, checkout-api, online-payments, tax-identification]
---

## Overview

Adyen’s 2026-12-27 Checkout API v72 TEST reference describes POST /verifyShopperTaxIdentification. The merchant submits a shopper’s Indian Permanent Account Number (PAN) for verification. Successful verification provides an opaque token for a subsequent /payments request. The guide mentions regulatory requirements in some countries without naming a regulator or establishing merchant eligibility (lines 5–10, 17–22, 40).

## Key takeaways

The request requires merchantAccount, shopperReference and shopperTaxIdentification. The nested object requires taxCountryCode (IN), taxIdentificationNumber and taxIdentificationType (PAN). The unique shopperReference must exclude PII, contain at least three characters and retain its case in /payments. The table marks required properties without separately specifying whole-body requiredness (lines 14–22).

HTTP 200 confirms request success. All response properties are marked optional. A valid result includes a token and masked identification. An invalid result includes a reason and no token. Missing verified name or date of birth produces invalid with missingVerifiedDetails. Handle unfamiliar reason codes using result and reason (lines 26–39).

Submit the token as shopperTaxIdentification.verifiedShopperTaxIdentificationToken in /payments with the same shopperReference. It expires six hours after issuance by default. /payments rejects expired tokens, so verify again for a replacement (line 40). Error responses cover 400, 401, 403, 422 and 500 (lines 43–105).

> [!info] Documentation changes
> Both 2026-11-02 and 2026-12-27 describe the same Checkout v72 TEST operation and successful-verification token handoff (lines 5–10 in both). The 2026-11-02 wiki’s statement that the token is required in /payments needs qualification. The earlier reference used that wording for a successful verification while marking the response token optional (2026-11-02 lines 7, 26–40). It did not establish a requirement for every payment. The revised reference specifies the nested payment field, matching shopperReference, six-hour default lifetime, rejection on expiry and renewed verification (2026-12-27 lines 18, 34–40).
>
> The merchant account description shifts from the account requesting verification to the intended transaction account. December adds case sensitivity and a three-character minimum for shopperReference, specifies ISO 3166-1 alpha-2 and expands PAN. The required properties, PII prohibition and supported IN/PAN combination remain unchanged (2026-11-02 lines 17–22 and 2026-12-27 lines 17–22). November gave valid and invalid as examples and described a reference for the verification attempt. December defines both outcomes, restricts the reference and masked identification to valid results, excludes the full name and documents extensible invalid-result codes and incomplete verified details (2026-11-02 lines 32–40 and 2026-12-27 lines 32–40). The optional response markers and error schemas remain unchanged (both dates, lines 26–40 and 43–105). These revisions do not date runtime enforcement.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-11-02

The following summary and its line numbers refer to the 2026-11-02 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-02

This 2026-11-02 capture is [[adyen]]'s Checkout API v72 TEST reference for `POST /verifyShopperTaxIdentification`. The endpoint submits a shopper's tax identification for verification where collecting and verifying tax information is required for regulatory compliance. On successful verification, it returns an opaque token for submission in `/payments`. The listed server is `https://checkout-test.adyen.com/v72`; the `latest` URL does not establish current version, live availability or merchant eligibility.

### Key takeaways · 2026-11-02

- The request-body table marks `merchantAccount`, `shopperReference` and `shopperTaxIdentification` **Yes**, along with nested `taxCountryCode`, `taxIdentificationNumber` and `taxIdentificationType`. `shopperReference` is the merchant's unique shopper reference, binds verification to that shopper context, and must exclude PII such as name or email. The table gives required *properties*; it does not separately state whole-body requiredness (raw lines 12–22).
- Initially only `IN` is supported for `taxCountryCode` and `PAN` for `taxIdentificationType`. No default, numeric limit or idempotency contract is specified in this captured endpoint page (raw lines 19–22).
- HTTP `200 Success` says the request succeeded, while `result` is optional and may, for example, be `valid` or `invalid`. Optional fields include `reason`, `reasonCode`, `taxVerificationReference`, a masked `verifiedShopperTaxIdentification` object and `verifiedShopperTaxIdentificationToken`. The token represents successful verification and is required in `/payments`; a 200 response alone does not establish a valid result or guarantee a token (raw lines 24–40).
- The page lists 400 request-reading, 401 authentication, 403 permissions, 422 validation and 500 server errors, with their response fields at raw lines 43–105. It specifies no deletion, propagation, asynchronous outcome, reversal or downstream payment result contract. Verification and token handoff do not themselves establish payment authorization, capture, settlement or live eligibility.

### Detail locators · 2026-11-02

- Purpose, endpoint and TEST v72 server: raw lines 5–10.
- Request identities, required property markers and initial country/type scope: raw lines 12–22.
- Success response, optional result and token: raw lines 24–40.
- Error status descriptions and schemas: raw lines 43–105.

### Related · 2026-11-02

- [[adyen-online-payments]] — Checkout API integration context.

## Raw Sources

- [[raw/adyen/api-explorer/Checkout/latest/post/verifyShopperTaxIdentification/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Checkout/latest/post/verifyShopperTaxIdentification/2026-11-02|POST /verifyShopperTaxIdentification reference, captured 2026-11-02]]
