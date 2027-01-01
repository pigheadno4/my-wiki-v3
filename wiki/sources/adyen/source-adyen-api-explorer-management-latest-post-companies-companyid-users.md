---
title: "POST /companies/{companyId}/users — create a company user | Adyen"
type: source
date_ingested: 2026-11-03
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/post/companies/(companyId)/users"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/post/companies/(companyId)/users/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/post/companies/(companyId)/users/2026-11-03.md"
tags: [adyen, management-api, customer-area, users, sso, roles]
---

## Overview

The 2026-12-27 Management API reference documents POST /companies/{companyId}/users on the listed v3 TEST server. The caller needs the Management API—Users read and write credential role to create a user for the specified company account (lines 5–25).

## Key takeaways

Optional accountAccess requires company, merchantAccounts and accountGroups together. Company access covers all the company’s merchant accounts. Empty lists assign nothing of their respective types. With company false and both lists empty, the request returns 422 and creates no user (lines 9, 31–34, 198–199).

Do not combine accountAccess with top-level associatedMerchantAccounts or accountGroups. Without accountAccess, empty or omitted lists for both give company access. Otherwise access is limited to the listed merchant accounts and groups (lines 9–11, 31–36).

Required request fields are email, username and name with firstName and lastName. The full name allows 1–80 characters. Optional loginMethod accepts Email or SSO. SSO requires prior configuration with Adyen (lines 37–44).

A 200 reports success. Optional response accountAccess distinguishes direct assignments from group-derived merchant access (lines 111–135). All three request examples contradict the username-equals-email rule, and the response example uses a v1 self link despite the listed v3 server (lines 18, 44, 48–108, 249–259).

> [!warning] Contradiction
> Conflict persists between the username rule and examples in both captures. The wiki’s 2026-11-03 summary also overstated the optional account and role arrays as grants. The November tables described user associations and roles without specifying how omitted or empty account lists determined access (2026-11-03 lines 27–35, 112–122). The 2026-12-27 reference explicitly documents company access when both legacy lists are empty or omitted without accountAccess, and otherwise limits access to the listed accounts and groups. It adds optional accountAccess to the request and 200 response, requires all three children when present, prohibits mixing the request formats and specifies 422 with no user created for an accountAccess request leaving no access (2026-12-27 lines 9–11, 31–36, 120–127, 198–199). November described 422 only as validation failure (2026-11-03 lines 186–187). The operation, credential role, v3 TEST server, identity requirements, SSO prerequisite, response codes and examples remain unchanged. Both captures require username to equal email but illustrate different values, and both show a v1 response self link (2026-11-03 lines 5–36, 38–123, 126–254 and 2026-12-27 lines 5–44, 46–135, 138–266). The documentation change does not establish when runtime behavior changed.

## Related

- [[adyen]] · [[adyen-customer-area-iam]]

## Historical snapshot · 2026-11-03

The following summary and its line numbers refer to the 2026-11-03 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-03

This 2026-11-03-captured [[adyen]] Management API reference describes creating a user under the company account identified by required path `companyId`. The listed server is TEST `https://management-test.adyen.com/v3`, and the calling API credential needs **Management API—Users read and write**. The company-account path ID, the new user's username/email and the returned user ID are distinct identities. See [[adyen-customer-area-iam]]. [Raw: lines 5–21, 29–36, 116–123]

### Key takeaways · 2026-11-03

- The request-body table marks `email`, `name` and `username` required; `name` has a 1–80 character allowed length and required `firstName` and `lastName` children. It says `username` must be the same as `email`. The table does not separately state whole-body requiredness. [Raw: lines 24–36]
- Optional inputs are account-group IDs, associated merchant-account IDs, role names, a time-zone database name and `loginMethod` (`Email` or `SSO`). The stated condition for requesting SSO is that SSO is already configured with Adyen before creating the user. The account and role arrays are grants associated with this user, not identities of the calling API credential. [Raw: lines 27–35]
- A `200` reports request success and a user response. Its schema marks returned `email`, `id`, `roles`, `timeZoneCode` and `username` required, while `active`, account groups, associated merchant accounts, apps and `name` are optional. The example has `active: true`, but this does not guarantee that every created user is immediately active, has a working SSO/login session, or has a particular role/account entitlement. [Raw: lines 101–123, 225–253]
- The listed error cases are `400` request, `401` authentication, `403` permission, `422` validation and `500` server errors, each with a problem-body table. The page states no idempotency, retry, propagation or user-notification rule. It lists no live server. [Raw: lines 13–14, 126–223]

> [!warning] Contradiction
> The request table requires `username` to equal `email`, but all three request examples use `"username": "johnsmith"` with `"email": "john.smith@example.com"`. The response example repeats `johnsmith`. The examples do not resolve whether that mismatched input is valid. [Raw: lines 36, 40–100, 229–253]

> [!warning] Contradiction
> The listed TEST server is `/v3`, while the `200` response example's `_links.self.href` uses `/v1/companies/.../users/...`. The snapshot does not reconcile the version difference. [Raw: lines 13–14, 245–248]

### Detail locators · 2026-11-03

- Purpose, credential role, TEST server and company-account ID: raw lines 5–21.
- Request fields, SSO condition and username rule: raw lines 24–36.
- Three request examples and username/email mismatch: raw lines 38–100.
- `200` response-field requiredness: raw lines 101–123.
- Errors and problem-body schemas: raw lines 126–223.
- `200` example, optional active flag and `/v1` self link: raw lines 225–253.

### Related · 2026-11-03

- [[adyen-customer-area-iam]] — Customer Area user and SSO context
- [[adyen-api-access]] — separate web-service credential identity and permissions

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/post/companies/(companyId)/users/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/post/companies/(companyId)/users/2026-11-03|Management API company-user creation — captured 2026-11-03]]
