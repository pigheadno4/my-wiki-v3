---
title: "November 2026 Create a Person on an Accounts v2 Account"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/persons/create"
raw_files:
  - "stripe-api-v2-core-persons-create-2026-11-07.md"
tags: [stripe, connect, accounts, api-v2]
---

## Add an individual to the Account identity

`POST /v2/core/accounts/{account_id}/persons` adds an individual to an Account's identity and returns a Person object. The request table lists identity and contact details, typed identification numbers, a relationship, a `person_token` and other inputs as optional at the top level. Conditional validation can still require particular values (raw lines 5–14, 79–152, 158–208).

- [[source-stripe-connect-accounts-v2-connected-account-configuration#November 2026 marketplace connected account creation and prefill]] — Dated Marketplace Accounts v2 creation, prefill and identity example.

## Country and eligibility checks

Platforms in mandated countries such as France require a Person Token. The error table distinguishes wrong-account, wrong-type, v1, expired and invalid tokens and a token reused with a different idempotency key. A separate error covers fields that cannot accompany `person_token`. The endpoint also distinguishes unavailable v2 access, incompatible accounts, v1 Account or Customer IDs, a generic 404 and a 429 account-update concurrency limit (raw lines 158–159, 181–189, 191–208).

The account permits at most one representative, at most one legal guardian, and at most one authorizer. Adding an additional Person for an individual business type receives `individual_additional_person_not_allowed` (raw line 184). A legal guardian requires an existing representative and cannot be the representative. An authorizer cannot be a representative. Additional terms of service are restricted to the legal guardian. An owner cannot have 0% ownership, and aggregate Person ownership cannot exceed 100%. Certain roles depend on identity type, structure and country. Separate country checks cover identity country, address country and typed ID numbers (raw lines 160–182, 185–188, 192, 200).

## Endive example

The `2026-10-28.endive` fixture submits identity and relationship details and returns a `v2.core.account_person`. It shows only the type in the returned ID number entry. This is evidence of the displayed response only (raw lines 11–39, 43–77).

> [!warning] Contradiction
> The Create fixture's Person ID starts with `person_test_…` while its response displays `livemode=true`. The sample leaves runtime-mode interpretation, verification status and general ID-value disclosure behavior unverified (raw lines 43–77).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Account Persons]]
- [[source-stripe-api-v2-core-accounts]]
- [[source-stripe-api-v2-core-persons-object]]
- [[source-stripe-api-v2-core-person-tokens-create]]
- [[source-stripe-api-persons]] and [[source-stripe-api-persons-create]] for the v1 Persons API.

## Raw Sources

- [[raw/stripe-api-v2-core-persons-create-2026-11-07|Create a person API reference]]
