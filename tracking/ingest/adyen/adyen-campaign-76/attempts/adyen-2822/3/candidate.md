---
title: "Management API: Get merchant payment method details"
type: source
date_ingested: 2026-11-06
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/get/merchants/(merchantId)/paymentMethodSettings/(paymentMethodId)"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/get/merchants/(merchantId)/paymentMethodSettings/(paymentMethodId)/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/get/merchants/(merchantId)/paymentMethodSettings/(paymentMethodId)/2026-11-05.md"
tags: [adyen, management-api, payment-methods, merchant-account]
---

## Overview

The 2026-12-27 Management API reference documents GET /merchants/{merchantId}/paymentMethodSettings/{paymentMethodId} on the v3 Test server. The caller needs the Management API—Payment methods read role on its API credential and both required string path IDs to retrieve one merchant account’s payment method configuration (lines 5–22).

## Key takeaways

A 200 response requires a resource id. Optional allowed indicates permission to receive payments, which Adyen sets to true after merchant-account screening. Enabled configuration and verificationStatus are separate optional fields. A 204 supplies no details (lines 26–31, 45, 105, 118, 226, 242–243).

Each item in optional associatedPaymentMethods requires enabled, id and type. The table marks businessLineId optional but describes it as required for a platform model (lines 54–57, 65).

For accel, nyce, pulse and star, optional networkProcessingMode distinguishes auth, which requires manual capture of funds unless automatic capture is configured for the transaction, from sale, where capture occurs automatically together with authorization (lines 32–34, 157–159, 187–189, 205–207). PayPal directCapture defaults to true and overrides merchant capture settings when true (lines 177–179).

The wiki flags an unresolved attribution problem. Both diners.reuseMidNumber and diners.serviceLevel name JCB despite a separate jcb object. Neither capture establishes whose MID is reused or who receives settlement and handles disputes under Diners gatewayContract (2026-11-05 lines 81–84, 124–127 and 2026-12-27 lines 84–87, 127–130).

Boncard, Plaid CA and Pix details appear at December lines 63–64, 168–172 and 184–186. Error schemas cover 400, 401, 403, 422, 429 and 500 (lines 246–362). Configuration alone establishes neither live eligibility nor payment success.

> [!info] Documentation changes
> The 2026-11-05 and 2026-12-27 captures retain the same GET, v3 Test server, credential role and required path IDs (both lines 5–22). The 2026-11-06 wiki summary overstated the evidence by saying the GET has no idempotency setting or Live endpoint. Both captures list only the Test server and document no idempotency parameter or request body (2026-11-05 lines 13–26 and 2026-12-27 lines 13–26). Neither establishes what other environments or implementations support.
>
> The 2026-11-05 response listed processingType for accel, nyce, pulse and star (lines 32–36, 154–158, 175–179, 192–196). The 2026-12-27 response retains it and adds optional networkProcessingMode for those four methods (lines 32–37, 157–162, 187–192, 205–210). With auth, manual capture of funds is required unless automatic capture is configured for the transaction. With sale, capture occurs automatically together with authorization.
>
> Compared with 2026-11-05 lines 57–62, 159–164 and 172–175, the 2026-12-27 response adds optional boncard, paybybank_plaid_ca and pix objects (lines 63–65, 163–173, 181–187). The earlier optional valuelink.terminalId row (2026-11-05 lines 208–213) is absent from the December Valuelink block (2026-12-27 lines 222–226). Boncard’s terminalId belongs to a different object. The omission establishes neither runtime removal nor migration.
>
> The optional afterpayTouch.supportEmail and ebt.fnaNumber strings had brief descriptions on 2026-11-05 (lines 39–41, 92–93). On 2026-12-27, Afterpay specifies a monitored customer support address and excludes placeholder, no-reply, internal and personal addresses. EBT specifies a seven-digit FNA number (lines 40–42, 95–96).
>
> The wiki identifies the same unresolved Diners/JCB attribution in both captures. The diners.reuseMidNumber and diners.serviceLevel descriptions name JCB alongside a separate jcb object (2026-11-05 lines 81–84, 124–127 and 2026-12-27 lines 84–87, 127–130). Neither capture resolves the intended MID reuse, settlement or dispute responsibilities for Diners.
>
> The required resource id, optional configuration and verification fields, associated-item requirements, platform condition, PayPal capture default and override, 204 response and error schemas remain unchanged (2026-11-05 lines 44, 53–56, 62, 102, 115, 168–171, 213, 229–349 and 2026-12-27 lines 45, 54–57, 65, 105, 118, 177–180, 226, 242–362). Neither capture provides a JSON payload example or establishes when any runtime behavior changed.

## Related

- [[adyen]] · [[adyen-account-structure]]

## Historical snapshot · 2026-11-05

The following summary and its line numbers refer to the 2026-11-05 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-05

The captured Management API `GET /merchants/{merchantId}/paymentMethodSettings/{paymentMethodId}` returns details for the merchant account and payment method identified by the two required path IDs. It lists the Test `https://management-test.adyen.com/v3` server and requires the caller's API credential to have **Management API—Payment methods read**. This is a configuration read, not a payment or method-activation request. [[adyen]] [[adyen-account-structure]]

### Key takeaways · 2026-11-05

- A `200` means the read request succeeded. Its response schema requires `id`, the resource identifier. `type` is an optional payment-method variant; `reference`, merchant category code, MID, countries, currencies, store IDs, and method-specific objects are optional. The raw response table is the locator for those fields and their conditional or method-specific descriptions.
- `allowed` is optional and indicates whether receiving payments is allowed; the page says Adyen sets it true after screening the merchant account. `enabled` separately indicates enabled or disabled configuration. `verificationStatus` is optional with `valid`, `pending`, `invalid`, or `rejected` values. These fields should not be collapsed into one readiness state. The optional `associatedPaymentMethods` parent lists methods updated as part of an associated transition; each item marks `enabled`, `id`, and `type` required within that item.
- The response's `businessLineId` description says it is required if the caller is a platform model, though the response table marks the field optional. This is a response-field condition, not an additional GET input. Some method-specific fields carry their own defaults or limits: for example, optional PayPal `directCapture` defaults true, and the PayPal `payerId` description specifies 13 single-byte alphanumeric characters. Transaction-description text recommends 22 characters and warns banks may truncate longer strings; that recommendation is not a universal request limit here.
- The page also documents `204` as successful processing with no additional content, so that status supplies no resource readback. It lists 400, 401, 403, 422, 429, and 500 error responses. The captured GET has no body, idempotency setting, mutation, deletion, propagation or approval transition, Live endpoint, or payment-outcome guarantee. A returned configuration does not itself prove current Live eligibility, successful authorization, capture, settlement, or bank receipt.

### Detail locators · 2026-11-05

- Purpose, credential role, Test server, and two required path IDs: raw lines 5–22.
- `200` response identity, `allowed`, associated transitions, `businessLineId`, countries/currencies, and `enabled`: raw lines 26–102. Method-specific detail continues through lines 103–226; `id` is line 115, PayPal fields are lines 168–171, `verificationStatus` is line 213.
- `204` no-content response and error statuses/body schemas: raw lines 229–349. This captured page has no request or response JSON example.

### Related · 2026-11-05

- [[adyen-account-structure]] — merchant-account placement of payment-method configuration.
- [[adyen-payment-method-variants]] — variant terminology; a variant name is not an activation or payment result.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/get/merchants/(merchantId)/paymentMethodSettings/(paymentMethodId)/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/get/merchants/(merchantId)/paymentMethodSettings/(paymentMethodId)/2026-11-05|Pinned Management API payment-method detail GET reference]]
