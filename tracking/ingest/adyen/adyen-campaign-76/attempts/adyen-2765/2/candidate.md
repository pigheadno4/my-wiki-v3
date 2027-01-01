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

A 200 response can include store and merchant identifiers, business lines, address, statements, split configuration and status. Top-level fields are marked optional, with conditional requirements for multiple merchant business lines, regional address codes and Brazilian CNPJ (lines 29–49). Within localizedInformation, localShopperStatement is required, with both scripts required for Japan. Optional localStoreName and localizedAddress arrays support Japanese payment method onboarding and permit empty arrays (lines 50–57).

For Adyen for Platforms merchants, splitConfiguration can include a profile ID and a balance account ID. Both are optional. The booking destination depends on split logic. Stores start active. Inactive blocks new terminal transactions while allowing outstanding captures. Closed status is irreversible. The store’s terminals are reassigned to merchant inventory. A successful lookup establishes neither booking nor payment readiness (lines 62–70).

Errors cover 400, 401, 403, 422 and 500 (lines 73–170). The wiki flags two example discrepancies. The self-link uses /v1 despite the listed /v3 server, and Springfield Shop contains a space outside the reference character list (lines 18, 60, 192–196).

> [!warning] Contradiction
> Conflict persists within both captures. The wiki identifies a /v1 example self-link against the listed TEST /v3 server and a space in the example reference Springfield Shop outside the allowed character list (2026-11-03 lines 18, 56, 188–192 and 2026-12-27 lines 18, 60, 192–196). Neither example establishes runtime behavior.
>
> The 2026-11-03 wiki summary’s description of all top-level response fields as optional was too broad if read as unconditional. Both tables mark them No, but both descriptions require businessLineIds when the merchant account has multiple business lines and externalReferenceId for Brazilian CNPJ (2026-11-03 lines 46–48 and 2026-12-27 lines 46–48). These conditions concern response fields and add no GET inputs.
>
> On 2026-11-03, lines 50–55 described local shopper statements without script-specific character lists and said Adyen would convert and validate differently formatted phone numbers. On 2026-12-27, lines 50–59 specify statement character sets, add optional localStoreName and localizedAddress arrays for Japanese payment method onboarding, and retain E.164 formatting while omitting the conversion and validation statement. The omission does not establish a runtime change.
>
> The operation, credential roles, live-limit note and required path parameter remain unchanged (both dates lines 5–25). Both split identifiers remain optional. Closed store status remains irreversible, with terminal reassignment described separately (2026-11-03 lines 58–61 and 2026-12-27 lines 62–65). The error schemas and success example are unchanged (2026-11-03 lines 69–196 and 2026-12-27 lines 73–200).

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
