---
title: "Adyen Management API v3: List stores for a merchant account"
type: source
date_ingested: 2026-11-03
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/get/merchants/(merchantId)/stores"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/get/merchants/(merchantId)/stores/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/get/merchants/(merchantId)/stores/2026-11-03.md"
tags: [adyen, management-api, stores, point-of-sale]
---

## Overview

The 2026-12-27 Adyen Management API reference documents GET /merchants/{merchantId}/stores for paginated retrieval of a merchant account’s stores. The caller’s API credential must have either Management API—Stores read or Management API—Stores read and write. The listed server is TEST v3. Live requests are rate-limited without a stated numeric limit (lines 5–18).

## Key takeaways

The path requires merchantId. Optional queries are reference, pageSize (default 10, maximum 100) and pageNumber (lines 22–33). A 200 response requires itemsTotal and pagesTotal but permits omission of data and pagination links. A 204 confirms successful processing without additional content (lines 37–54, 86–91).

Store response fields include conditional address, business-line and external identifier requirements, Japanese localization, optional platform split settings and sub-merchant details (lines 55–85). New stores automatically receive active status. Inactive status blocks new terminal transactions while allowing outstanding captures. Closure is irreversible and returns terminals to merchant inventory. Reading status establishes neither terminal readiness nor payment completion (line 80).

The wiki identifies inconsistencies in the 200 example. Its links use v1, its pagination links disagree with the counts and returned stores, and both store references contain spaces outside the listed character set (lines 18, 32, 75, 202–256). Error schemas appear at lines 94–191.

> [!warning] Contradiction
> Conflict between the documented contract and the 200 example persists in both captures. The wiki identifies v1 links despite the v3 TEST server, two stores on a page linked with pageSize=1, pagesTotal of 1 despite next and last links to page 2, and spaces in both example references despite the response character rule (2026-11-03 lines 18, 32, 73, 191–260 and 2026-12-27 lines 18, 32, 75, 193–262). The 2026-11-03 wiki summary overstated the optional reference query as a defined filter. Both captures describe it only as the store reference and specify no matching behavior (2026-11-03 lines 28–33 and 2026-12-27 lines 28–33).
>
> On 2026-11-03, optional localizedInformation listed only the required localShopperStatement array, with both ja-Hani and ja-Kana required for Japan (lines 69–71). On 2026-12-27, the response schema retains that requirement and adds optional localStoreName and localizedAddress arrays for Japanese payment method onboarding. Both new arrays may be empty. Store names list the two possible scripts without requiring both. Each address’s script determines its fields, and nonempty Japanese address arrays require both scripts (lines 69–73).
>
> The 2026-11-03 phoneNumber description said Adyen converts and validates other formats against E.164 (line 72). The 2026-12-27 description retains the E.164 format with the plus sign and country code but omits that assurance (line 74). This omission establishes no runtime change. The operation, credential roles, parameters, remaining response fields, status values, response codes and example are unchanged (2026-11-03 lines 5–70, 71, 73–260 and 2026-12-27 lines 5–70, 73, 75–262).

## Related

- [[adyen]] · [[adyen-pos-store-management]]

## Historical snapshot · 2026-11-03

The following summary and its line numbers refer to the 2026-11-03 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-03

This 2026-11-03-captured Management API v3 reference describes `GET /merchants/{merchantId}/stores`, a paginated list of stores for the merchant account named by required path `merchantId`. The listed server is TEST `https://management-test.adyen.com/v3`; Live requests are said to have rate limits, but this page gives no numeric limit. The `latest` URL and TEST server do not establish current Live availability or caller access. See [[adyen]] and [[adyen-pos-store-management]].

### Key takeaways · 2026-11-03

- The calling API credential must have either `Management API—Stores read` or `Management API—Stores read and write`. The required `merchantId` is a merchant-account identifier, not a company, legal-entity or store ID. Optional query `reference` filters by store reference; optional `pageSize` defaults to 10 and has a maximum of 100; optional `pageNumber` selects a page. No request body or idempotency behavior is specified for this GET.
- A 200 says the request succeeded. Required top-level `itemsTotal` and `pagesTotal` report counts; optional `data` contains store objects and optional `_links` contains pagination references. Within a present `_links`, `first`, `last` and `self` are marked required, while `next` and `prev` are conditional on adjacent pages. A separate 204 denotes successful processing with no additional content. A successful response therefore does not guarantee a populated store list.
- Listed store fields include Adyen-generated store `id`, `merchantId`, `reference`, address, business-line IDs, external reference, shopper-statement fields, optional split-configuration IDs, `status`, and conditional sub-merchant data. These are response-schema fields, not additional GET inputs. The raw table has optional parent objects with required nested fields and country/business-line/external-reference conditions; consult the schema before using individual values.
- The `status` description says new stores are automatically `active`; `inactive` blocks new terminal transactions while outstanding capture remains possible; `closed` is irreversible and reassigns terminals to merchant inventory. Listing a status is readback, not evidence that this GET created, changed or closed a store, boarded a terminal, enabled payment methods, authorized a payment or completed capture. Generic errors include 400, 401, 403, 422 and 500.

> [!warning] Contradiction
> The endpoint lists the TEST `/v3` server (raw line 18), but the sample pagination and store `href` values use `/v1` (lines 200–209, 233, 254). The example also reports `itemsTotal: 2`, `pagesTotal: 1` while linking a last/next page 2 with `pageSize=1` (lines 200–214). Do not treat those example links or counts as a consistent v3 pagination contract.

### Detail locators · 2026-11-03

- Purpose, required role, Live rate-limit notice, server, path and query parameters: pinned raw lines 5–33.
- 200 pagination and store response schema, including nested conditions and status semantics: lines 35–85; 204 no-content response: lines 88–89.
- Error descriptions and problem fields: lines 92–189; inconsistent illustrative 200 response: lines 191–259.

### Related · 2026-11-03

- [[adyen-pos-store-management]] — store administration and terminal-readiness context.
- [[adyen-api-access]] — API credential and role context.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/get/merchants/(merchantId)/stores/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/get/merchants/(merchantId)/stores/2026-11-03|Merchant store list snapshot]]
