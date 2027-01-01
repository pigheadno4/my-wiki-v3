---
title: "Adyen Classic Payment API v68: POST /authorise"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Payment/latest/post/authorise"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Payment/latest/post/authorise/2026-12-27.md"
  - "adyen/api-explorer/Payment/latest/post/authorise/2026-09-15.md"
tags: [adyen, classic-payment-api, authorisation, api-reference]
---

## Overview

The December 27, 2026 reference describes inactive Classic Payment API v68 TEST POST /authorise. The payment flow creates a payment and attempts an authorization hold. Cards allow later capture or cancellation. Non-card methods typically capture automatically during authorization. New integrations should use Checkout /payments. For an existing integration using /authorise, contact Adyen and migrate to Checkout (lines 5–18).

## Key takeaways

The request table requires amount with currency and minor-unit value, merchantAccount and reference. The reference identifies the payment in all communication with you about its status. Its maximum length is 80 characters. Uniqueness per payment is recommended (lines 45–51, 217, 263).

Validate browserInfo on your server before submitting browser payments. Missing or incomplete data prevents browser 3DS2 initiation and can leave an authorized payment without liability shift. Native app 3DS2 authentication requires no browserInfo. Include userAgent and acceptHeader for mobile redirect support (lines 84–100).

When enrolling a new user, the optional boolean storeClickToPayProfile controls whether to store the shopper's card in their Click to Pay profile. True requires shopperEmail, shopperName with firstName and lastName, and telephoneNumber (lines 278–280, 293–294).

HTTP 200 confirms request success. Check resultCode for authorization, failure or further action. Authentication-only flows skip payment authorization. Neither a hold nor HTTP 200 proves card capture or settlement (lines 7, 317, 370, 576–597).

> [!warning] Contradiction
> Conflict identified by the wiki between request descriptions and recurring examples in both captures. On 2026-09-15 and 2026-12-27, lines 74 and 102 require bankAccount or card in a payment request, yet the ContAuth example omits both. Line 262 requires recurringProcessingModel when a payment request creates a token to store payment details or uses stored details, yet the storage and reuse examples omit it (2026-09-15 lines 469–535, 2026-12-27 lines 470–536). Adyen does not expressly identify these discrepancies or document a runtime exception.
>
> The wiki's summary of the 2026-09-15 capture incorrectly called reference a merchant reference used in merchant communication. Both captures say reference identifies the payment in all communication with you about payment status. Neither identifies the recipient as the merchant. The merchantAccount field identifies the account for processing the transaction (both dates, lines 217 and 263). Adyen's globally unique 16-character pspReference separately identifies the transaction or request (2026-09-15 line 594, 2026-12-27 line 595).
>
> The earlier wiki summary also understated the failure rule by saying refusal reasons may accompany failures. Both tables mark resultCode and refusalReason optional overall, but both descriptions say the authorization response includes both values when a transaction fails (2026-09-15 lines 595–596, 2026-12-27 lines 596–597).
>
> On 2026-09-15 line 91 already required full browserInfo for web 3DS and specified mobile redirect inputs. On 2026-12-27 line 91 adds server validation before submission, browser 3DS2 ineligibility and possible authorization without liability shift when data is missing or incomplete, and the native app 3DS2 authentication exception. The child requirements and javaScriptEnabled default of true remain unchanged (both dates, lines 92–100).
>
> September went directly from store to telephoneNumber. December adds the optional boolean storeClickToPayProfile, which determines whether to store the shopper's card in their Click to Pay profile when enrolling a new user. True requires shopperEmail, shopperName with firstName and lastName, and telephoneNumber. No default or successful storage is established (2026-09-15 lines 278–280, 292–294, 2026-12-27 lines 278–280, 292–295).
>
> The spacing change before the threeDSAuthenticationOnly default leaves it false (2026-09-15 line 369, 2026-12-27 line 370). The inactive v68 TEST operation, migration guidance, examples, response fields, result values and HTTP statuses remain unchanged (both dates, lines 5–18, 2026-09-15 lines 373–705, 2026-12-27 lines 374–706). These documentation changes do not establish deployment dates, runtime enforcement or live eligibility.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This captured [[adyen]] **Classic Payment API**, not Checkout API, reference describes `POST /authorise`. It creates a payment with an Adyen `pspReference` and attempts an authorization hold. For cards, the amount can later be captured or cancelled; non-card methods typically auto-capture as part of authorization. The page labels the endpoint **inactive** and unsupported for new integrations: use Checkout `/payments` for a new integration and contact Adyen about migrating an existing one. The captured server is `https://pal-test.adyen.com/pal/servlet/Payment/v68`; the `latest` URL does not establish a currently live latest version or live endpoint.

### Key takeaways · 2026-09-15

- The request table marks `amount`, `merchantAccount` and merchant `reference` required; `amount.currency` and `amount.value` are required children, with value in minor units. `reference` identifies the payment in merchant communication and is distinct from Adyen's response `pspReference`.
- The table describes either `bankAccount` or `card` in a payment request, but the recurring ContAuth sample supplies stored-detail identifiers without either field. Do not treat that table sentence as a universal schema rule for the recurring sample. `shopperReference` and `recurringProcessingModel` have recurring/token use conditions. Raw card examples and their fields are historical Classic API examples, not Checkout `/payments` schema or a recommendation to pass raw card data.
- 3DS2 inputs depend on channel and flow. `billingAddress` is conditionally required for browser/mobile 3DS2, `browserInfo` for web 3DS, and the table gives mobile redirect fields and Visa/JCB email/phone/IP conditions. Within optional `threeDS2RequestData`, `deviceChannel` is marked required; authentication-only flags and several 3DS fields have separate conditions. Use the raw field descriptions and relevant guide for the selected flow.
- HTTP 200 says the **request** succeeded. Optional `resultCode` can report `Authorised`, other final outcomes, pending/received states, or further 3DS/shopper action; authentication-only outcomes are not payment authorization. The `pspReference` identifies the request/transaction, and refusal reasons may accompany declined or errored authorization. Request success or an authorization hold does not itself establish later card capture or settlement.
- The raw reference lists 400, 401, 403, 422 and 500 error categories. Its example error bodies illustrate responses, not a complete set of possible codes.

### Detail locators · 2026-09-15

- Purpose, inactive/migration warning and v68 TEST server: raw lines 5–18.
- Core request fields and conditions: raw lines 22–102, 201–294; 3DS2 nested schema: lines 294–369.
- Alternative request examples, including 3DS, card, recurring and split flows: raw lines 373–572.
- 200 response fields and result states: raw lines 573–596; error response shapes and examples: lines 599–705.

### Related · 2026-09-15

- [[adyen-online-payments]] — provider-level online payments and migration route.
- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration]] — Classic integration guide and historical prerequisites.
- [[source-adyen-docs-online-payments-upgrade-your-integration-migrate-to-checkout-api]] — migration guidance.
- [[adyen-3d-secure]] — broader 3DS context; this raw retains the Classic v68 fields.

## Raw Sources

- [[raw/adyen/api-explorer/Payment/latest/post/authorise/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Payment/latest/post/authorise/2026-09-15|Classic Payment v68 POST /authorise capture]]
