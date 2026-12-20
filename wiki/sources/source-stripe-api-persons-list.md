---
title: "Stripe — List Persons"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/persons/list"
raw_files:
  - "stripe-api-persons-list-2026-11-07.md"
tags: [stripe, api-v1, connect, persons, pagination]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/accounts/{account_id}/persons`. It requires the Account path ID and lists people associated with the account's legal entity in reverse creation order. The optional `relationship` object filters on the person's relationship to the account's company. Its linked query view gives further filter details (raw lines 5–16 and 88–100).

## Paging and response

Use `ending_before` for the previous page or `starting_after` for the next. Set `limit` to 1–100 or use the default of 10. `data` contains [[source-stripe-api-persons-object|Person objects]] and is empty when no more are available. See [[source-stripe-api-pagination|API v1 List pagination]] for the general paging contract (raw lines 93–107).

The `2026-10-28.endive` example asks for up to three records. The response shows `has_more=false` and one Person with `verification.status=unverified`. The sample does not establish every field returned after Connect onboarding starts or which relationship filter keys are accepted (raw lines 11–86 and 99–100).

## Related

- [[source-stripe-api-persons]] — Persons API family and its separate data-visibility rule after Connect onboarding starts.
- [[source-stripe-api-accounts]] — Account-level operations and onboarding.

- [[source-stripe-api-v2-core-persons-list]] — Separate Accounts v2 Persons list API and its operation-specific scope.

## Raw Sources

- [[raw/stripe-api-persons-list-2026-11-07|List Persons API, captured 2026-11-07]]
