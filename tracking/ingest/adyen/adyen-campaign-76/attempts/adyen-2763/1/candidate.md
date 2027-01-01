---
title: "Adyen Management API v3: list stores"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/get/stores"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/get/stores/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/get/stores/2026-09-15.md"
tags: [adyen, management-api, pos, stores, pagination, api]
---

## Overview

The 2026-12-27 Management API v3 reference documents GET /stores for paged store retrieval. It lists the TEST server and requires the caller’s API credential to have Management API—Stores read or Management API—Stores read and write. Live requests are rate limited without a stated quota (lines 5–18).

## Key takeaways

All query parameters are optional. merchantId identifies the merchant account and reference identifies the store reference. pageNumber selects a page and pageSize defaults to 10 with a maximum of 100 (lines 22–28).

A 200 response requires itemsTotal and pagesTotal. Both data and pagination _links are optional. If present, pagination _links requires first, last and self. See lines 38–65 and 76–82 for nested requirements and country-specific conditions. Lines 64–69 cover Japanese localization and E.164 phone numbers.

Optional store status is active automatically at creation. Inactive blocks new terminal transactions while allowing outstanding captures. Closed is irreversible and returns terminals to merchant inventory. Reading status establishes neither terminal readiness nor payment success (line 75).

Lines 85–182 document errors. The wiki identifies inconsistencies in the example’s v1 paths, page counts and store references containing spaces against the documented route, pagination and allowed characters (lines 5–28, 70, 184–253).

> [!warning] Contradiction
> Conflict between the documented operation and its example persists in both captures. The wiki finds v1 merchant-scoped pagination links alongside the TEST v3 GET /stores operation, page 2 links despite pagesTotal of 1, two records despite pageSize of 1 and spaces in store references outside the listed character set (2026-09-15 lines 5–28, 68, 182–251 and 2026-12-27 lines 5–28, 70, 184–253).
>
> The 2026-10-30 wiki summary overstated the September evidence by saying the response was limited to stores accessible to the credential. Both captures require one of the two Stores roles to make the request and describe insufficient permissions, but neither defines how credentials restrict individual returned records (2026-09-15 lines 7–13, 25–28, 49, 123–124 and 2026-12-27 lines 7–13, 25–28, 49, 125–126).
>
> On 2026-09-15, optional localizedInformation listed only the required localShopperStatement array. On 2026-12-27 it also lists optional localStoreName and localizedAddress arrays for Japanese payment method onboarding. Both accept empty arrays. Japanese addresses otherwise require both ja-Hani and ja-Kana. The existing requirement for Japanese shopper statements in both scripts remains (September lines 64–65 and December lines 64–67). September line 67 described conversion and validation of other phone formats. December line 69 retains E.164 wording but omits that assurance. This does not establish a runtime change. The externalReferenceId conditions at line 62 in both captures are unchanged, as are the status values, totals, error schemas and example (September lines 73–80, 83–180, 182–251 and December lines 75–82, 85–182, 184–253).

## Related

- [[adyen]] · [[adyen-pos-store-management]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured Management API v3 reference documents `GET /stores`, a paged read of store records. The listed server is `https://management-test.adyen.com/v3`. The page requires an API credential with **Management API—Stores read** or **Management API—Stores read and write** role; the response is limited to the stores accessible to that credential, not proof of operational readiness. See [[adyen]] and [[adyen-pos-store-management]].

### Key takeaways · 2026-09-15

- The optional query filters are merchant-account `merchantId` and store `reference`; `pageSize` defaults to 10 and is capped at 100, while `pageNumber` selects a page. The response marks `itemsTotal` and `pagesTotal` required, while top-level `_links` and `data` are optional. Within `_links`, first/last/self are marked required if that object appears; next/prev are conditional.
- A store entry can include Adyen-generated `id`, owning `merchantId`, store `reference`, address, business-line IDs, localized shopper statements, split configuration and sub-merchant data. The response table's conditional descriptions for address/state, business lines, external references and sub-merchant fields should not be mistaken for query requirements of this read; use the raw field rows for their exact scope.
- The `status` field is optional in the response schema and may be `active`, `inactive` or `closed`. The reference says active is assigned automatically on creation; inactive blocks terminals under the store from accepting new transactions while outstanding captures remain possible; closed is irreversible and reassigns terminals to merchant inventory. Reading a status does not create a store, activate a terminal, configure a payment method or prove a successful POS transaction.
- The page notes live-environment rate limits without giving numbers. It lists `400`, `401`, `403`, `422` and `500` errors. Its `200` example is internally inconsistent: links use **v1 merchant-scoped** paths although the listed server is **v3 `/stores`**, and `pagesTotal: 1` accompanies a last/next link to page 2 and two records despite `pageSize=1`. Treat the example as illustrative, not an implementation endpoint or pagination invariant.

### Detail locators · 2026-09-15

- Purpose, role requirement, live rate-limit note and v3 test server: raw lines 5–18.
- Optional filters and page controls: lines 20–28.
- Response page counts, links, store identity, field conditions and statuses: lines 30–80.
- Error meanings and problem-body schema: lines 83–180.
- Inconsistent v1 paths, page counts and illustrative stores: lines 182–251.

### Related · 2026-09-15

- [[adyen-pos-store-management]] — store administration and operational lifecycle.
- [[adyen-terminal-management]] — separate terminal assignment and boarding context.
- [[source-adyen-docs-point-of-sale-design-your-integration-determine-account-structure-automate-store-management]] — broader Management API automation guide.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/get/stores/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/get/stores/2026-09-15|GET /stores API Explorer capture]]
