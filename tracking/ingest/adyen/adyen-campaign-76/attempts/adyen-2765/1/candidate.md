---
title: "Adyen Management API v3: get a store"
type: source
date_ingested: 2026-11-03
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/get/stores/(storeId)"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/get/stores/(storeId)/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/get/stores/(storeId)/2026-11-03.md"
tags: [adyen, management-api, pos, stores]
---

## Overview

The 2026-12-27 Management API reference documents GET /stores/{storeId} on the listed TEST v3 server. The caller supplies the unique store ID as a required string path parameter. The API credential needs Management API—Stores read or Management API—Stores read and write. Live requests are rate-limited, with no values given here (lines 5–25).

## Key takeaways

A 200 response can include store and merchant identifiers, business lines, address, statements, split configuration and status. The table marks top-level fields optional, but descriptions specify conditions for multiple merchant business lines, regional address codes and Brazilian CNPJ (lines 29–49). Within localizedInformation, localShopperStatement is required, with both scripts required for Japan. Optional localStoreName and localizedAddress support Japanese payment method onboarding and allow empty arrays (lines 50–57).

For Adyen for Platforms merchants, split configuration identifies a profile and a destination account subject to split logic. It does not confirm booking. Stores start active. Inactive blocks new terminal transactions while allowing outstanding captures. Closure is irreversible and returns the store’s terminals to merchant inventory. A successful lookup does not establish payment readiness (lines 62–70).

Errors cover 400, 401, 403, 422 and 500 (lines 73–170). The wiki flags two example discrepancies. The self-link uses /v1 despite the listed /v3 server, and Springfield Shop contains a space outside the reference character list (lines 18, 60, 192–196).

> [!warning] Contradiction
> Conflict within both captures persists. The wiki identifies a /v1 example self-link against the listed TEST /v3 server and a space in the example reference Springfield Shop outside the allowed character list (2026-11-03 lines 18, 56, 188–192 and 2026-12-27 lines 18, 60, 192–196). Neither example establishes runtime behavior. The 2026-11-03 wiki summary’s description of all top-level fields as optional needs qualification. Both tables mark them No, but both descriptions require businessLineIds when the merchant account has multiple business lines and externalReferenceId for Brazilian CNPJ (2026-11-03 and 2026-12-27 lines 46–48). These are response descriptions, not additional GET inputs.
>
> On 2026-11-03, lines 50–55 described local shopper statements without script-specific character lists and said Adyen would convert and validate differently formatted phone numbers. On 2026-12-27, lines 50–59 specify statement character sets, add optional localStoreName and localizedAddress arrays for Japanese onboarding, and retain E.164 formatting while omitting the conversion and validation statement. The omission does not establish a runtime change. The operation, roles, live-limit note, path parameter, store status values and effects, error schemas and example remain unchanged (2026-11-03 lines 5–25, 61, 69–196 and 2026-12-27 lines 5–25, 65, 73–200).

## Related

- [[adyen]] · [[adyen-pos-store-management]]

## Historical snapshot · 2026-11-03

The following summary and its line numbers refer to the 2026-11-03 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-03

This 2026-11-03-captured Management API reference documents `GET /stores/{storeId}`, a role-gated read of the store identified by the required path `storeId`. The listed TEST server is `https://management-test.adyen.com/v3`; the API credential needs **Management API—Stores read** or **Management API—Stores read and write**. It notes live rate limits without stating values. See [[adyen]] and [[adyen-pos-store-management]].

### Key takeaways · 2026-11-03

- A `200` response can return the Adyen-generated store `id`, owning merchant-account `merchantId`, human-readable `reference` (store code), `address`, `businessLineIds`, `externalReferenceId`, localized/shopper statements, `splitConfiguration`, `subMerchantData`, and `_links`. The response table marks top-level fields optional; nested fields marked required apply within their objects. Conditions in the response descriptions, such as multiple merchant business lines, country/state requirements, Brazil CNPJ and Japan scripts, do not add request parameters to this GET.
- `splitConfiguration.balanceAccountId` identifies a balance account to which a split amount must be booked depending on separate split logic; `splitConfigurationId` identifies the profile. These are configuration references, not evidence that a payment was split or booked. `subMerchantData` is scoped to registered payment facilitators transacting on standalone terminals.
- Optional `status` can be `active`, `inactive` or `closed`. The page says active is assigned on store creation; inactive blocks terminals under the store from new transactions while outstanding captures remain possible; closed is irreversible and reassigns those terminals to merchant inventory. A readback does not change status or establish terminal assignment, boarding, payment-method availability, payment execution or financial finality.
- The reference lists `400`, `401` authentication, `403` permissions, `422` validation and `500` server errors with problem-body fields. It does not state idempotency, mutation/propagation or asynchronous approval semantics for this read.

> [!warning] Contradiction
> The listed TEST server is `/v3`, but the `200` example's `_links.self.href` points to `/v1/stores/...`. The example does not establish the v3 route's returned link shape; use the listed server and endpoint contract, and treat that link as illustrative.

### Detail locators · 2026-11-03

- Raw lines 5–25: purpose, credential roles, live-limit note, v3 TEST server and required store ID.
- Raw lines 27–66: response identity, merchant/business-line associations, conditional descriptions, split/sub-merchant fields and status effects.
- Raw lines 69–166: errors and problem response schema; lines 168–195: illustrative `200` example and `/v1` self-link conflict.

### Related · 2026-11-03

- [[adyen-pos-store-management]] — store administration and lifecycle context.
- [[source-adyen-api-explorer-management-latest-get-stores]] — paged store list reference.
- [[source-adyen-docs-point-of-sale-design-your-integration-determine-account-structure-automate-store-management]] — broader automation guide.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/get/stores/(storeId)/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/get/stores/(storeId)/2026-11-03|2026-11-03 GET store reference]]
