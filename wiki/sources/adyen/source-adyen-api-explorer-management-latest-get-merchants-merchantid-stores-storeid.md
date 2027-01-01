---
title: "Get a merchant store | Adyen Management API v3"
type: source
date_ingested: 2026-11-03
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/get/merchants/(merchantId)/stores/(storeId)"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/get/merchants/(merchantId)/stores/(storeId)/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/get/merchants/(merchantId)/stores/(storeId)/2026-11-03.md"
tags: [adyen, management-api, point-of-sale, stores, merchants]
---

## Overview

The 2026-12-27 Adyen Management API reference documents GET /merchants/{merchantId}/stores/{storeId} on the TEST v3 server. The caller must supply both string path identifiers and use an API credential with Management API—Stores read or Management API—Stores read and write. Live rate limits are unspecified numerically (lines 5–26).

## Key takeaways

The 200 table marks every top-level field No under Required. The descriptions require businessLineIds for merchant accounts with multiple business lines and externalReferenceId for Brazilian CNPJ. Otherwise, unspecified businessLineIds default to the merchant account’s business line (lines 28–50).

Within optional localizedInformation, localShopperStatement is required. Japan requires both ja-Hani and ja-Kana statements. Optional localStoreName and localizedAddress arrays support Japanese payment method onboarding and may be empty. Nonempty Japanese address arrays require both scripts. Statement and store-name character rules differ (lines 51–58).

Creation assigns active. Inactive blocks new terminal transactions but permits outstanding captures. Closed is irreversible and returns terminals to merchant inventory. Reading status proves neither terminal readiness nor payment success (line 66).

A 204 returns no content. All five error schemas mark requestId optional (lines 74–175).

The wiki flags the example’s /v1/stores/... self link and spaced reference Springfield Shop against the merchant-scoped v3 operation and reference character rule (lines 5, 17–18, 61, 196–200).

> [!warning] Contradiction
> Conflict persists in both captures. The wiki flags the space in the example reference Springfield Shop against the allowed character set and the example’s /v1/stores/... self link against the documented merchant-scoped TEST v3 operation (2026-11-03 lines 5, 17–18, 57, 192–196 and 2026-12-27 lines 5, 17–18, 61, 196–200). The 2026-11-03 wiki summary overstated the error contract by saying error bodies include requestId. All five schemas already marked it optional and still do (2026-11-03 lines 87, 107, 127, 147, 167 and 2026-12-27 lines 91, 111, 131, 151, 171). Both captures qualify the top-level No markers with requirements for multiple business lines and Brazilian CNPJ (both dates, lines 47–49). On 2026-11-03, localizedInformation described only localShopperStatement and gave a generic value description (lines 51–54). On 2026-12-27, the response retains Japan’s two-script statement requirement, specifies character sets and adds optional localStoreName and localizedAddress arrays for Japanese payment method onboarding (lines 51–58). December retains E.164 but omits November’s statement about converting and validating other phone formats (2026-11-03 line 56 and 2026-12-27 line 60). These edits do not establish runtime changes. The request, credential roles, store status values and effects, response codes and example remain unchanged (2026-11-03 lines 5–26, 62, 70–200 and 2026-12-27 lines 5–26, 66, 74–204).

## Related

- [[adyen]] · [[adyen-pos-store-management]]

## Historical snapshot · 2026-11-03

The following summary and its line numbers refer to the 2026-11-03 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-03

This [[adyen]] Management API reference, captured 2026-11-03, describes `GET /merchants/{merchantId}/stores/{storeId}` to retrieve one store's details. The listed server is `https://management-test.adyen.com/v3`. The API credential needs either **Management API—Stores read** or **Management API—Stores read and write**; the page notes live rate limits without numeric values. See [[adyen-pos-store-management]] for the store administration context.

### Key takeaways · 2026-11-03

- Both path parameters are required strings: `merchantId` identifies the merchant account, and `storeId` identifies the store. This is a scoped read, with no request body or query parameters in the captured page. [Raw: lines 20–26]
- A `200` response has a store-detail schema with optional top-level fields including Adyen-generated `id`, owning `merchantId`, `reference`, address, business-line IDs, shopper statements, split configuration, status, and registered payment-facilitator `subMerchantData`. Nested required flags apply inside their optional parent objects; they do not make the parents required. The `204` alternative says processing succeeded with no additional content, so it supplies no store representation. [Raw: lines 28–71]
- The status description says a newly created store is `active`; `inactive` blocks new terminal transactions while outstanding captures can still proceed; `closed` is irreversible and reassigns terminals to merchant inventory. A retrieved status alone does not establish assigned/boarded terminals, enabled payment methods, an authorized payment, or settlement. The response also describes optional business-line, split-configuration and sub-merchant identities; those IDs are not interchangeable with the merchant account or store ID. [Raw: lines 47–67]
- `400`, `401`, `403`, `422`, and `500` cover malformed request, authentication, permissions, validation, and server processing errors. Error bodies include problem details and `requestId`; use the error sections for their field-level requiredness. [Raw: lines 74–171]

> [!warning] Contradiction
> The listed server is Management API `/v3`, but the `200` example's `_links.self.href` points to `/v1/stores/...`. The example's `reference` is `Springfield Shop` with a space, while the field description allows letters, digits, hyphens and underscores. Treat the example as illustrative; it does not settle the endpoint version or allowed reference syntax. [Raw: lines 17–18, 57, 173–200]

### Detail locators · 2026-11-03

- Purpose, role requirement, live rate-limit note and TEST v3 server: raw lines 5–18.
- Required path identities: raw lines 20–26.
- Response fields and nested/conditional descriptions: raw lines 28–67.
- `204` and error response schemas: raw lines 70–171.
- Illustrative `200` response and its v1/reference mismatches: raw lines 173–200.

### Related · 2026-11-03

- [[adyen-pos-store-management]] — merchant store administration and readiness context.
- [[source-adyen-api-explorer-management-latest-get-stores]] — separate paged store-list reference.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/get/merchants/(merchantId)/stores/(storeId)/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/get/merchants/(merchantId)/stores/(storeId)/2026-11-03|Management API get merchant store — captured 2026-11-03]]
