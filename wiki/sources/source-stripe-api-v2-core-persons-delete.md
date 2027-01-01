---
title: "November 2026 Delete an Accounts v2 Person"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/persons/delete"
raw_files:
  - "stripe-api-v2-core-persons-delete-2026-11-07.md"
tags: [stripe, connect, accounts, api-v2]
---

## Delete an Account-associated Person

`DELETE /v2/core/accounts/{account_id}/persons/{id}` deletes a Person associated with an Account. The illustrated request uses bearer authentication and `Stripe-Version: 2026-10-28.endive`. The response attributes document the deleted object's `id` and nullable `object` type. The example shows `object=v2.core.account_person` and `deleted=true`; the attribute table omits `deleted` (raw lines 5–35).

## Documented scope and errors

The 400 rows cover incompatible Accounts, Accounts v2 access, newer API version or Connect onboarding, and use of v1 Account or Customer IDs in v2 Account APIs. The table also gives generic 404 `not_found` and 429 `account_rate_limit_exceeded`, described as an account update concurrency limit. Protected-role rules, data retention, and a deletion-specific concurrency policy are unspecified in this capture (raw lines 37–47).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Account Persons]]
- [[source-stripe-api-v2-core-persons-create]]
- [[source-stripe-api-v2-core-persons-object]]
- [[source-stripe-api-persons-delete]] for the separately documented v1 deletion rules.

## Raw Sources

- [[raw/stripe-api-v2-core-persons-delete-2026-11-07|Delete a person API reference]]
