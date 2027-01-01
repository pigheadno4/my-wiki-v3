---
title: "List company account users | Adyen Management API v3"
type: source
date_ingested: 2026-11-03
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/get/companies/(companyId)/users"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/get/companies/(companyId)/users/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/get/companies/(companyId)/users/2026-11-03.md"
tags: [adyen, management-api, company-accounts, users, customer-area]
---

## Overview

The 2026-12-27 Adyen Management API reference lists the TEST v3 server for GET /companies/{companyId}/users. The caller’s API credential requires Management API—Users read and write to list users of the specified company account. Returned roles describe those users. The reference does not establish successful login or effective access (lines 5–14, 50–68).

## Key takeaways

The companyId path string is required. Optional queries support partial or complete username matching, pageSize (default 10, maximum 100) and pageNumber (no stated default). No request body is documented (lines 16–29).

A 200 response requires itemsTotal and pagesTotal. Pagination links and data are optional. Each user requires email, id, roles, timeZoneCode and username. See lines 39–52 and 63–70 for nested link and name requirements.

Optional data[].accountAccess requires accountGroups, company and merchantAccounts when present. Company access covers the company and all its merchant accounts. The direct merchant list excludes group-derived accounts but includes direct assignments already covered by company access. Separate accountGroups and associatedMerchantAccounts fields remain optional. Empty-list and removal instructions describe requests or updates elsewhere, not changes made by this GET (lines 53–60).

Lines 73–170 document 400, 401, 403, 422 and 500 errors. Each error schema makes requestId optional.

> [!info] Documentation changes
> On 2026-11-03, the user schema listed optional accountGroups and associatedMerchantAccounts without a direct-access object (lines 50–56). On 2026-12-27, it retains those fields and adds optional data[].accountAccess with three required children when present. Its merchantAccounts excludes group-derived accounts but includes direct assignments also covered by company access (lines 50–60). The November wiki’s description of a “captured read of user records” overstated the evidence. Both captures document a 200 response schema, with optional data, rather than an observed retrieval (2026-11-03 lines 33–50, 2026-12-27 lines 33–50). The GET, TEST v3 server, credential role, queries and pagination are unchanged (both dates lines 5–49), as are the remaining user fields, totals and errors (2026-11-03 lines 53–166, 2026-12-27 lines 57–170). The added response documentation establishes neither a rollout date nor a new way to modify access through GET.

## Related

- [[adyen]] · [[adyen-customer-area-iam]]

## Historical snapshot · 2026-11-03

The following summary and its line numbers refer to the 2026-11-03 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-03

This [[adyen]] Management API reference, captured 2026-11-03, describes `GET /companies/{companyId}/users`, a paged list of users for a company account. Its listed server is `https://management-test.adyen.com/v3`. The calling API credential must have **Management API—Users read and write**, even though this operation is a GET. The returned user records are distinct from the caller's API credential. See [[adyen-customer-area-iam]] for the user-access context and [[adyen-api-access]] for API credential scope.

### Key takeaways · 2026-11-03

- The required `companyId` path string identifies the company account. Optional queries are `username` for partial or complete matching, `pageSize` (default 10, maximum 100), and `pageNumber` with no stated default. The page specifies no request body. [Raw: lines 16–29]
- The `200` response contains optional pagination `_links` and optional `data` array, with required `itemsTotal` and `pagesTotal`. Within each returned user object, `email`, user `id`, `roles`, `timeZoneCode`, and `username` are marked required; optional fields include `active`, apps, account groups, associated merchant accounts, and name. Nested required flags apply to an item or optional parent when present, not to the entire optional `data` array or `_links` object. [Raw: lines 31–66]
- The response describes listed account associations and roles, plus an `active` boolean. A list response is a captured read of user records; it does not demonstrate a particular user's working login, SSO/MFA enrollment, effective current access, API-key authority, or a completed account or payment operation. [Raw: lines 50–66]
- The reference lists `400` request interpretation, `401` authentication, `403` permission, `422` validation, and `500` server failures. Error bodies use problem-detail fields, including `requestId`; see the raw tables for exact requiredness. [Raw: lines 69–166]

### Detail locators · 2026-11-03

- Purpose, API credential role and TEST v3 server: raw lines 5–14.
- Company path and optional filters/pagination: raw lines 16–29.
- Response pagination and user-record fields: raw lines 31–66.
- Error categories and schemas: raw lines 69–166.

### Related · 2026-11-03

- [[adyen-customer-area-iam]] — human user and role context.
- [[adyen-api-access]] — separate API credential identity, roles and scope.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/get/companies/(companyId)/users/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/get/companies/(companyId)/users/2026-11-03|Management API company users list — captured 2026-11-03]]
