---
title: "November 2026 Update an Accounts v2 Person"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/persons/update"
raw_files:
  - "stripe-api-v2-core-persons-update-2026-11-07.md"
tags: [stripe, connect, accounts, api-v2]
---

## Account-scoped Person update

`POST /v2/core/accounts/{account_id}/persons/{person_id}` updates a Person associated with an Account and returns a Person object. The request supports optional identity and contact fields, agreement attestations, documents, typed IDs, relationship fields and a `person_token`. The error table gives `immutable_identity_param` when account state makes an identity field immutable (raw lines 5–22, 67–140, 167).

## Role, ownership and token constraints

The account permits at most one legal guardian and at most one representative. A legal guardian requires an existing representative, cannot also be the representative and is the only person permitted to sign additional terms of service. An owner cannot have 0% ownership and total Person ownership cannot exceed 100% (raw lines 148–150, 172–173, 177, 185).

Platforms in mandated countries such as France require a Person Token. Errors distinguish wrong-account tokens, wrong token type, v1 tokens, invalid and expired tokens, and incompatible parameters passed alongside `person_token`. `token_already_used` is specifically described for reuse with a different idempotency key. The capture gives no outcome guarantee for reuse with the same key (raw lines 168–170, 176–178, 183–184, 190–191). Other errors cover availability and eligibility for Accounts v2, v1 Account and Customer IDs, generic 404 and a 429 configured account-update concurrency limit with no numeric threshold here (raw lines 146–147, 174, 180, 188–193).

## Endive example

The `2026-10-28.endive` request illustrates a date-of-birth update. The response shows the field in a `v2.core.account_person` object (raw lines 11–22, 26–65).

> [!warning] Contradiction
> The response Person ID starts with `person_test_…`, while the same response has `livemode=true`. The fixture leaves the mode interpretation and a successful live update unverified (raw lines 26–64).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Account Persons]]
- [[source-stripe-api-v2-core-persons-object]]
- [[source-stripe-api-v2-core-person-tokens-create]]
- [[source-stripe-api-persons-update]] for the v1 update route.

## Raw Sources

- [[raw/stripe-api-v2-core-persons-update-2026-11-07|Update a person API reference]]
