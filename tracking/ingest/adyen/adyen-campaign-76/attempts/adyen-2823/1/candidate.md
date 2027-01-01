---
title: "Update merchant payment-method settings | Adyen Management API v3"
type: source
date_ingested: 2026-11-06
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/patch/merchants/(merchantId)/paymentMethodSettings/(paymentMethodId)"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/paymentMethodSettings/(paymentMethodId)/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/paymentMethodSettings/(paymentMethodId)/2026-11-05.md"
tags: [adyen, management-api, payment-methods, merchant-configuration]
---

## Overview

The 2026-12-27 Management API v3 reference documents PATCH /merchants/{merchantId}/paymentMethodSettings/{paymentMethodId} on the listed TEST server. The caller updates an existing merchant payment method using both required path IDs and an API credential with Management API—Payment methods read and write (lines 5–23).

## Key takeaways

All listed top-level request properties are optional. The reference leaves whole-body requiredness unspecified. A method-specific object may be necessary, but the introduction mentions type without a corresponding top-level request row (lines 8, 26–135).

Boncard assigns a 6–10-character alphanumeric terminalId. Within optional ebt, the seven-digit fnaNumber is required. The request includes paybybank_plaid_ca transaction descriptions, which cannot be configured in TEST (lines 39–40, 67–68, 114–117).

A 200 indicates request success and requires a resource id in the response. A 204 indicates successful processing without additional content. Adyen sets allowed to true after merchant screening. Enabled status alone establishes neither screening approval nor payment execution (lines 152–153, 171, 231, 244, 352, 368–369).

The 200 schema describes network processing modes for accel, nyce, pulse and star, and separate Pix Pay by Bank and Pix Recurring indicators. These fields appear only in the response table (lines 26–135, 158–160, 283–285, 310–315, 331–333).

> [!warning] Contradiction
> Conflict in the earlier wiki interpretation. The 2026-11-05 summary said omitting countries or currencies defaults them to all supported values. Both captures describe those defaults without specifying whether omission during PATCH resets existing restrictions (2026-11-05 lines 50, 55 and 2026-12-27 lines 52, 57). The earlier wiki also treated type as a request field in the introduction. Both introductions make additional details conditional on method type, but neither request table establishes that a top-level type is accepted or required (2026-11-05 lines 8, 26–129 and 2026-12-27 lines 8, 26–135).
>
> The operation, TEST v3 server, credential role and path requirements remain unchanged (both captures lines 5–23). December adds optional boncard and paybybank_plaid_ca objects to the request and 200 response, specifies seven digits for ebt.fnaNumber without changing its requirement markers, and expands Afterpay support email guidance (2026-11-05 lines 35–39, 65–66, 108–112, 159–161, 177–183, 212–213, 279–284 and 2026-12-27 lines 35–41, 67–68, 110–118, 166–168, 184–192, 221–222, 289–299).
>
> December adds optional networkProcessingMode to four network response objects and two Pix configuration flags. The earlier valuelink.terminalId response row is absent in December (2026-11-05 lines 152–153, 274–275, 292–296, 312–313, 328–333 and 2026-12-27 lines 158–160, 283–285, 307–315, 331–333, 348–352). The examples and response codes remain unchanged (2026-11-05 lines 131–147, 349–495 and 2026-12-27 lines 137–153, 368–514). These changes document the reference as captured, without establishing deployment dates, runtime removal or merchant eligibility.

## Related

- [[adyen]] · [[adyen-payment-method-variants]]

## Historical snapshot · 2026-11-05

The following summary and its line numbers refer to the 2026-11-05 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-05

This 2026-11-05-captured Management API reference describes `PATCH /merchants/{merchantId}/paymentMethodSettings/{paymentMethodId}`: it updates settings for the payment method identified by `paymentMethodId` under the merchant account identified by `merchantId`. Both are required path IDs. The listed server is TEST `https://management-test.adyen.com/v3`, and the caller's API credential needs **Management API—Payment methods read and write**. The endpoint configures a merchant payment method; it is not a Checkout payment request. See [[adyen]] and [[adyen-payment-method-variants]].

### Key takeaways · 2026-11-05

- The request table marks all its listed top-level fields optional, including `countries`, `currencies`, `enabled`, `storeId`/`storeIds` and the method-specific objects. The introduction says an additional object may be required depending on the method type; table-level optionality must therefore be read with type-specific prose. For example, `ebt.fnaNumber` is marked required within optional `ebt`, and the `jcb` description says Japan merchants need `midNumber`, `reuseMidNumber` and `serviceLevel`. The table does not independently declare whole-body requiredness. The sample with `EUR` and `NL` is illustrative, not an availability promise.
- Omitted `countries` and `currencies` default to all values the particular payment method supports. For transaction descriptions, the method-specific text says they cannot be configured in TEST; it recommends at most 22 characters because banks may truncate longer strings, which is guidance rather than a universal hard validation limit. `affirm.pricePlan` defaults to `core` when no selection is made. The full method-specific property catalog and conditions are in the raw request table.
- A `200` reports request success and can return `id` (marked required), `type`, `enabled`, scope, countries/currencies and method-specific details. Optional `associatedPaymentMethods` identifies other methods updated in an associated transition. Optional `allowed` is set true by Adyen after merchant screening, and optional `verificationStatus` has `valid`, `pending`, `invalid` and `rejected` values. Neither field is an input to this PATCH, and an `enabled` value does not by itself establish screening approval or a successful payment. `204` reports successful processing with no additional content.
- `400`, `401`, `403`, `422`, `429` and `500` error responses are listed. The page states no idempotency, later propagation, payment authorization, capture, settlement or bank-receipt guarantee. A returned configuration or optional status must be read at this snapshot's TEST scope.

> [!warning] Contradiction
> The introduction refers to the payment method `type` in the request and a type-dependent additional object, but the PATCH request-body table contains no top-level `type` property; `type` appears in the response table. The capture does not resolve whether a request type is accepted or needed. The required path `paymentMethodId` remains the documented target identifier.

### Detail locators · 2026-11-05

- Raw lines 5–23: update purpose, conditional type statement, caller role, TEST server and path IDs.
- Raw lines 26–129: request property table, method-specific conditions, defaults and transaction-description qualifications; lines 131–143: `EUR`/`NL` request example.
- Raw lines 146–346: `200` response schema, especially `allowed` (164), associated updates (173–176), `enabled` (222), `id` (235) and verification status (333); lines 349–350: `204`.
- Raw lines 353–469: error schemas; lines 471–495: illustrative `200` response.

### Related · 2026-11-05

- [[adyen-payment-method-variants]] — method-variant identity and account setup boundaries.
- [[adyen-online-payments]] — separate payment integration context.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/paymentMethodSettings/(paymentMethodId)/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/paymentMethodSettings/(paymentMethodId)/2026-11-05|2026-11-05 merchant payment-method settings PATCH reference]]
