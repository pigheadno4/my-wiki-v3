---
title: "November 2026 Create Connect Person Token API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tokens/create_person"
raw_files:
  - "stripe-api-tokens-create-person-2026-11-07.md"
tags: [stripe, connect, tokens, api]
---

## Purpose and key scope

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/tokens` with a required `person` object. The single-use token represents details for creating or updating a Person associated with a Connect account. Live token creation requires the application’s publishable key. In sandbox, either a secret or publishable key is accepted. Success returns the token and failure raises an error (raw lines 5–9 and 37–44).

The `2026-10-28.endive` example uses a secret-key placeholder and shows an unused non-live token with `type=person`. The [November Token object reference](https://docs.stripe.com/api/tokens/object) lists `account`, `bank_account`, `card`, and `pii` in its type description. The Person fixture gives a type outside that list. The sample leaves actual verification and minimum nested Person inputs unspecified (Person Token raw lines 11–35; Token object raw lines 69–73).

- [[source-stripe-api-v2-core-person-tokens-create]] — Separate Core Person Token creation in Accounts v2.

- [[source-stripe-api-persons-object#March 2025 Basil Person political exposure enum]] — 2025-03-31.basil reference. Person political_exposure wording and Token Create REST enum scope.

- [[source-stripe-api-persons-object#April 2025 Basil Person US CFPB data]] — 2025-04-30.basil reference. Dated Person demographic fields and v1 Person Token Create branch.

## Related Pages

- [[stripe-api-tokens#Token types and operations]] — token-type-specific routes.
- [[source-stripe-api-persons-create]] and [[source-stripe-api-persons-update]] — separate account Person operations.
- [[source-stripe-api-tokens-create-account]] — distinct Connect Account Token.
- [[source-stripe-legacy-apis#November 2026 Tokens API overview]] — tokenization overview.

## Raw Sources

- [[raw/stripe-api-tokens-create-person-2026-11-07|Create Connect Person Token API, captured 2026-11-07]]
