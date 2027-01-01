---
title: "PATCH /merchants/{merchantId}/users/{userId} — Update a user | Adyen"
type: source
date_ingested: 2026-11-03
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/patch/merchants/(merchantId)/users/(userId)"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/users/(userId)/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/users/(userId)/2026-11-03.md"
tags: [adyen, management-api, customer-area, users, iam]
---

## Overview

The 2026-12-27 Management API v3 reference documents PATCH /merchants/{merchantId}/users/{userId} on the listed TEST server. The caller’s API credential needs Management API—Users read and write to update the merchant user identified by both required path IDs (lines 5–22).

## Key takeaways

All listed request properties are optional, including accountGroups, active, email, loginMethod, name and its firstName and lastName, roles and timeZoneCode. The reference specifies no whole-body requirement, defaults or omission behavior. active sets active or inactive status. loginMethod accepts Email or SSO. The SSO prerequisite explicitly concerns configuration with Adyen before user creation (2026-12-27, lines 25–36).

A 200 reports success with a user schema. Optional name requires both names when present. Optional _links requires self when present, with optional href. A 204 reports success without additional content. Neither establishes effective access, SSO migration or login (lines 38–63).

The reference lists 400, 401, 403, 409, 422 and 500. A 409 covers existing access to a specified account, account group or role, or a username already in use. The request table lists neither an accounts field nor username. The four 409 examples illustrate these conflicts without adding request fields (lines 25–36, 66–183 and 185–235).

> [!info] Documentation changes
> The 2026-11-03 reference went directly from 403 to 422 and 500 (lines 106–163). The 2026-12-27 reference adds a 409 response for existing account, account-group or role access or a username already in use (lines 126–143), plus four examples (lines 185–235). The earlier wiki’s statement that the reference gave no conflict semantics applied to the November capture only. The December conflict description supplies no version-control or retry rules. The earlier wiki also described a self link too broadly. Both captures make _links optional, require self only within it and leave href optional (2026-11-03 and 2026-12-27, lines 46–48). The operation, TEST v3 server, credential role, path IDs, request fields, login methods, success schemas and 400–403 responses remain unchanged (both dates, lines 5–123). The 422 and 500 sections moved unchanged from 2026-11-03 lines 126–163 to 2026-12-27 lines 146–183. The new documentation does not establish when runtime behavior began or make username or accounts writable.

## Related

- [[adyen]] · [[adyen-customer-area-iam]]

## Historical snapshot · 2026-11-03

The following summary and its line numbers refer to the 2026-11-03 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-03

This 2026-11-03 Management API v3 reference describes `PATCH /merchants/{merchantId}/users/{userId}` on the listed `https://management-test.adyen.com/v3` server. It updates details of the user identified by required `userId` under required merchant `merchantId`. The caller's API credential needs `Management API—Users read and write`. A merchant user is distinct from the API credential making the request. See [[adyen]], [[adyen-customer-area-iam]] and [[adyen-api-access]].

### Key takeaways · 2026-11-03

- Every listed request-body field is optional: `accountGroups`, `active`, `email`, `loginMethod`, `name` with optional first/last names, `roles`, and `timeZoneCode`. The page does not specify a whole-body requiredness rule, default values, or whether omitted fields remain unchanged.
- `active: true` requests an active user; `false` requests inactive. `loginMethod` can be `Email` or `SSO`; the page says SSO must already be configured with Adyen before creating the user. That wording is a stated SSO prerequisite, not evidence that this PATCH enrolls a user in SSO or completes login.
- A `200` response says the request succeeded and its schema includes user `id`, `username`, `email`, `roles`, `timeZoneCode`, optional `active`, `accountGroups`, `apps`, `name`, and a self link. A separate `204` success has no additional content. Returned roles or an active flag are API readback, not proof of effective access, an authenticated session, or a completed SSO login.
- The reference lists `400`, `401` authentication required, `403` insufficient permissions, `422` validation error, and `500`. It gives no idempotency, propagation timing, asynchronous approval, or conflict/version semantics for this update. No live server is listed in the snapshot.

### Detail locators · 2026-11-03

- Endpoint purpose, credential role and TEST v3 server: raw lines 5–14.
- Required path IDs and optional request-body fields, including `active`, `loginMethod` and SSO wording: raw lines 16–36.
- `200` response fields and `204` status: raw lines 38–63.
- Error descriptions and repeated response schemas: raw lines 66–163.

### Related · 2026-11-03

- [[source-adyen-docs-account-users]] — Customer Area user-management guidance.
- [[source-adyen-docs-account-single-sign-on-set-up-sso]] — SSO setup guidance.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/users/(userId)/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/users/(userId)/2026-11-03|Pinned Adyen merchant-user update reference (2026-11-03)]]
