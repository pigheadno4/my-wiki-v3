---
title: "Adyen Management API: update company user details"
type: source
date_ingested: 2026-11-03
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/patch/companies/(companyId)/users/(userId)"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/patch/companies/(companyId)/users/(userId)/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/patch/companies/(companyId)/users/(userId)/2026-11-03.md"
tags: [adyen, management-api, users, api-access]
---

## Overview

The 2026-12-27 Management API reference documents PATCH /companies/{companyId}/users/{userId} on TEST v3. The caller’s API credential needs Management API—Users read and write. Both path IDs are required strings. The caller can update a company user’s details, roles and account access (lines 5–9, 23–55).

## Key takeaways

Optional accountAccess replaces all access assignments without changing roles. Supply company, merchantAccounts and accountGroups together. Company access covers all company merchants. Empty nested lists clear their respective assignments. To remove company access, retrieve the current object, set company to false and resend it with the direct merchants and groups to retain. The last concurrent update to the same user applies (lines 9–19, 42–45).

Leaving no access returns 422 without changes. Invalid assignments or assignments the credential cannot grant also fail without changes (line 9).

Do not combine accountAccess with the older top-level lists. Supplying associatedMerchantAccounts replaces explicit merchant assignments and leaves company assignments unchanged. An empty list clears direct merchants. Empty top-level accountGroups preserves groups. Omitting either list preserves its assignments (lines 21, 42–48).

If SSO is to be used, configure it with Adyen before creating the user (line 50).

The 200 schema distinguishes direct merchants from group-derived associations. The wiki finds the 409 description unresolved against the instruction to resend retained assignments (lines 17, 110–134, 197–198).

> [!warning] Contradiction
> Conflict identified by the wiki within the 2026-12-27 reference. Lines 13–17 instruct callers removing company access to resend assignments the user still needs, while lines 197–198 and 393–429 describe 409 for access the user already has. The reference does not explain which retained assignments trigger a conflict. It also describes a username collision despite listing no username request property (lines 39–55, 431–441).
>
> The 2026-11-03 wiki summary gave the less precise deadline of before using SSO. Both captures already specified that if SSO is to be used, it must be configured with Adyen before creating the user. This prerequisite does not apply to the Email option. The earlier summary’s blanket claim that no limits were specified also overlooked the restriction of loginMethod to Email or SSO (2026-11-03 line 32, 2026-12-27 line 50). Neither capture defines a separate PATCH migration procedure.
>
> The 2026-11-03 reference listed optional top-level accountGroups and associatedMerchantAccounts without replacement or empty-list rules (lines 25–37). The 2026-12-27 reference specifies that supplying associatedMerchantAccounts replaces explicit merchant assignments without changing company assignments. Omitting either list preserves its assignments. Empty associatedMerchantAccounts clears direct merchants, while empty top-level accountGroups preserves groups (lines 21, 46–48). December also adds complete accountAccess replacement, prohibits combining it with those lists and documents concurrency and failure conditions (lines 9–21, 39–45).
>
> The operation, credential role, TEST v3 server, required IDs and existing request property requirements remain unchanged (2026-11-03 lines 5–37, 2026-12-27 lines 5–7, 23–36, 46–55). December adds optional response accountAccess, a 409 response and an explicit no-access 422 case. Existing 200 requirements and earlier error body schemas remain unchanged (2026-11-03 lines 39–161, 2026-12-27 lines 108–254). December adds request and response examples (lines 57–107, 256–441). Their v1 self links do not change the listed TEST v3 server.

## Related

- [[adyen]] · [[adyen-account-structure]] · [[adyen-customer-area-iam]]

## Historical snapshot · 2026-11-03

The following summary and its line numbers refer to the 2026-11-03 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-03

This 2026-11-03 Management API reference documents `PATCH /companies/{companyId}/users/{userId}`, which updates details of a user under the company account identified in the path. The calling API credential needs the `Management API—Users read and write` role. The listed server is TEST v3. A successful user update does not by itself prove login, account or payment access, merchant activation, or financial outcomes. [[adyen]] [[adyen-customer-area-iam]] [[adyen-account-structure]] [[adyen-api-access]]

### Key takeaways · 2026-11-03

- Both `companyId` and `userId` are required string path identifiers (raw lines 16–22).
- The request-body table lists optional `accountGroups`, `active`, `associatedMerchantAccounts`, `email`, `loginMethod`, `name`, `roles`, and `timeZoneCode`; `name.firstName` and `name.lastName` are also optional. `loginMethod` values are `Email` and `SSO`; the text requires SSO configuration with Adyen before using SSO (raw lines 25–37). No defaults or limits are specified.
- In the 200 response, `email`, `id`, `roles`, `timeZoneCode`, and `username` are marked required. `_links` is optional, with required `self` only inside a present `_links`; `name` is optional, with required first and last names only inside a present `name`. `active`, `apps`, account-group and merchant associations are optional (raw lines 39–61).

### Detail locators · 2026-11-03

- Purpose, credential role, TEST v3 server, path parameters, and request schema: raw lines 5–37.
- 200 user-response schema: raw lines 39–61.
- 400 request, 401 authentication, 403 permission, 422 validation, and 500 server-error schemas: raw lines 64–161. No response example is supplied.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/patch/companies/(companyId)/users/(userId)/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/patch/companies/(companyId)/users/(userId)/2026-11-03|Management API PATCH company user, captured 2026-11-03]]
