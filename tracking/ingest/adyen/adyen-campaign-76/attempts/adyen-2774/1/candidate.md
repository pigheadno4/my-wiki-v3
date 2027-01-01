---
title: "Adyen Management API v3: get company user details"
type: source
date_ingested: 2026-11-03
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/get/companies/(companyId)/users/(userId)"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/get/companies/(companyId)/users/(userId)/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/get/companies/(companyId)/users/(userId)/2026-11-03.md"
tags: [adyen, management-api, company-users, iam]
---

## Overview

The 2026-12-27 Management API v3 reference documents GET /companies/{companyId}/users/{userId} on the TEST server. The caller’s API credential must have Management API—Users read and write. Both path IDs are required strings identifying the company account and the user whose details the caller retrieves (lines 5–22).

## Key takeaways

The 200 response requires email, id, roles, timeZoneCode and username. Optional accountAccess reports direct assignments. When present, it requires accountGroups and merchantAccounts as string arrays and company as a boolean indicating access to the company and all its merchant accounts. Unlike associatedMerchantAccounts, accountAccess.merchantAccounts excludes accounts inherited through groups but includes directly assigned accounts already covered by company access. The empty-list and false instructions describe requests or updates elsewhere. This GET documents no access change (2026-12-27, lines 24–50).

Top-level accountGroups, associatedMerchantAccounts, active, apps, name and _links are optional. If supplied, name requires firstName and lastName, and _links requires self. Its href is optional. A successful read does not establish a user login or live authorization (lines 13–14, 26–50).

Errors cover unreadable requests (400), authentication (401), insufficient permissions (403), validation (422) and server failure (500). Each optional invalidFields array requires message, name and value in each entry (lines 53–150).

> [!info] Documentation changes
> On 2026-11-03, the 200 schema listed accountGroups and associatedMerchantAccounts as optional associations without a direct-assignment breakdown (lines 32–38). The earlier wiki’s description of account associations should not be read as identifying direct grants. On 2026-12-27, lines 35–38 add optional accountAccess with three required children when present. Its merchantAccounts excludes group-derived accounts but includes direct assignments already covered by company access. The original association fields remain optional (lines 39–42). Both captures retain the same GET, TEST v3 server, credential role and required path IDs (lines 5–22 in each), existing success fields and error schemas (2026-11-03, lines 24–46 and 49–146, 2026-12-27, lines 24–34, 39–50 and 53–150). The added request and update descriptions do not make this GET a write operation or establish when runtime behavior changed.

## Related

- [[adyen]] · [[adyen-customer-area-iam]]

## Historical snapshot · 2026-11-03

The following summary and its line numbers refer to the 2026-11-03 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-03

This 2026-11-03-captured Management API v3 reference describes `GET /companies/{companyId}/users/{userId}`, a read of one user under the company account named by the path. The listed TEST server is `https://management-test.adyen.com/v3`; the API credential requires **Management API—Users read and write**. Both `companyId` and `userId` are required path identifiers. See [[adyen]] and [[adyen-customer-area-iam]].

### Key takeaways · 2026-11-03

- A successful `200` response requires the user's `email`, `id`, `roles`, `timeZoneCode` and `username` in its table. It may also include `active`, apps, account groups, associated merchant accounts, name and resource links. If the optional `name` object appears, `firstName` and `lastName` are marked required within it; if `_links` appears, `self` is marked required within that object. These response fields are not request inputs.
- `companyId` identifies a company account; `userId` identifies a user. `associatedMerchantAccounts`, `accountGroups`, `apps` and `roles` have different meanings. The returned `active` flag is a readback, not evidence of a successful login, factor enrollment, effective access to every listed account or any API credential's permissions.
- The reference lists `400`, `401` (authentication required), `403` (insufficient permissions), `422` (validation), and `500` errors with a common problem-body shape. This GET does not document user creation/update/deactivation, idempotency, propagation timing, asynchronous approval or any payment outcome. The dated TEST capture does not prove current live authorization.

### Detail locators · 2026-11-03

- Raw lines 5–22 → operation, required credential role, TEST v3 server and both path IDs.
- Raw lines 24–46 → `200` user fields, required versus optional response properties and nested objects.
- Raw lines 49–146 → error categories and problem-body fields. No response example is present in this capture.

### Related · 2026-11-03

- [[adyen-customer-area-iam]] — Customer Area user and role context.
- [[adyen-api-access]] — distinct web service API credential context.
- [[source-adyen-docs-account-users]] — separate Customer Area user-management guide.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/get/companies/(companyId)/users/(userId)/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/get/companies/(companyId)/users/(userId)/2026-11-03|2026-11-03 user-detail endpoint reference]]
