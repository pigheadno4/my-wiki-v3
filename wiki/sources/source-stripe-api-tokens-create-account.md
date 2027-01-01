---
title: "November 2026 Create Connect Account Token API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tokens/create_account"
raw_files:
  - "stripe-api-tokens-create-account-2026-11-07.md"
tags: [stripe, connect, tokens, api]
---

## Purpose and key scope

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/tokens` with a required `account` object. The single-use token represents legal-entity information for creating or updating a Connect account. Live-mode token creation requires the application’s publishable key. In a sandbox, either the secret or publishable key is accepted (raw lines 5–9 and 38–45).

The `2026-10-28.endive` example uses a secret-key placeholder and shows a non-live, unused `account` token. The operation returns the created token or raises an error. The example illustrates token creation. Connected account creation, terms acceptance and verification are separate (raw lines 11–36 and 43–45).

- [[source-stripe-api-v2-core-account-tokens-create]] — Separate Core Account Token creation in Accounts v2.

- [[raw/stripe-changelog-basil-2025-04-30-us-cfpb-2026-11-07]] — 2025-04-30.basil reference. Dated business registration_date in Accounts v1 and Account Token Create.

- [[source-stripe-api-accounts-object#October 2025 Clover Accounts v1 representative declaration]] — 2025-10-29.clover reference. Dated Accounts v1 representative declaration and exact REST scope.

- [[source-stripe-api-accounts-object#July 2026 Dahlia Singapore Accounts v1 company addresses]] — 2026-07-29.dahlia reference. Dated Singapore Accounts v1 company address fields and API scopes.

## Related Pages

- [[stripe-api-tokens#Token types and operations]] — token-type-specific references.
- [[source-stripe-api-accounts-create]] and [[source-stripe-api-accounts-update]] — separate Connect Accounts v1 operations.
- [[source-stripe-legacy-apis#November 2026 Tokens API overview]] — family overview and dated tokenization guidance.

## Raw Sources

- [[raw/stripe-api-tokens-create-account-2026-11-07|Create Connect Account Token API, captured 2026-11-07]]
