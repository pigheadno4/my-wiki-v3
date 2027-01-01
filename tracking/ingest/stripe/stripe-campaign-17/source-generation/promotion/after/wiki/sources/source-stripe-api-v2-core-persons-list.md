---
title: "November 2026 List Accounts v2 Persons"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/persons/list"
raw_files:
  - "stripe-api-v2-core-persons-list-2026-11-07.md"
tags: [stripe, connect, accounts, api-v2]
---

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

- [[raw/stripe-api-v2-core-persons-list-2026-11-07|List persons API reference]]
