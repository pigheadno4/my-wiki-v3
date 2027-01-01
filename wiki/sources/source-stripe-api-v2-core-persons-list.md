---
title: "November 2026 List Accounts v2 Persons"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/persons/list"
raw_files:
  - "stripe-api-v2-core-persons-list-2026-12-29.md"
  - "stripe-api-v2-core-persons-list-2026-11-07.md"
tags: [stripe, connect, accounts, api-v2]
---

## December 29, 2026 · List persons

`GET /v2/core/accounts/{account_id}/persons` lists Persons associated with one Accounts v2 Account. The December reference adds three HTTP 400 errors for KYC read access.

Use a v2 Account ID. For KYC read errors, check whether the connected account’s country supports KYC sharing and whether the account can accept and has accepted the required full service agreement. Optional `limit` caps the item count and `page` supplies a pagination token.

> [!warning] Contradiction
> The response example pairs a `person_test_` ID with `livemode=true`. The example does not establish the runtime mode (lines 23–24, 48).

The 2026-11-07 error table had no KYC read entries (lines 85–95). The 2026-12-29 table adds three 400 errors covering inability to accept the full service agreement, unsupported country and missing acceptance (lines 85–98). The example changes `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` and `data[0].address.country` from `us` to `US` (both captures, lines 14, 30). Neither example change establishes a new requirement. Pagination inputs and response attributes are unchanged (both captures, lines 64–83).

Evidence — [[raw/stripe-api-v2-core-persons-list-2026-12-29|List persons, December 29]] · 2026-12-29 lines 5–15, 23–30, 48, 64–83, 85–98.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Account-scoped list and pagination

`GET /v2/core/accounts/{account_id}/persons` lists Persons associated with the Account. The request example uses bearer authentication and `Stripe-Version: 2026-10-28.endive` (raw lines 5–15). Optional `limit` sets a maximum item count and optional `page` supplies a page token. The response schema defines `data` and nullable `next_page_url` and `previous_page_url`. Each URL is null when its direction has no more pages, while the example response itself shows only `data`. The capture leaves sort order, filter options and limit defaults unspecified (raw lines 19–62, 64–83).

> [!warning] Contradiction
> The illustrated `v2.core.account_person` ID starts with `person_test_…` and the same object displays `livemode=true`. The example leaves the runtime-mode interpretation unverified (raw lines 21–25, 48).

## Documented errors

The 400 rows distinguish account incompatibility or access, a newer API version or Connect onboarding, and use of v1 Account or Customer IDs. The table also lists generic 404 `not_found` and 429 `account_rate_limit_exceeded`, worded as a configured account concurrency limit on updates. It gives no further List-specific concurrency policy (raw lines 85–95).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Account Persons]]
- [[source-stripe-api-v2-core-persons-object]]
- [[source-stripe-api-v2-overview#Lists and response shaping]]
- [[source-stripe-api-persons-list]] for the v1 filters and cursors.

## Raw Sources

- [[raw/stripe-api-v2-core-persons-list-2026-12-29|December 29, 2026 · List persons]]

- [[raw/stripe-api-v2-core-persons-list-2026-11-07|List persons API reference]]
