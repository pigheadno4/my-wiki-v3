---
title: "November 2026 Create an Account v2 Person Token"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/person-tokens/create"
raw_files:
  - "stripe-api-v2-core-person-tokens-create-2026-12-29.md"
  - "stripe-api-v2-core-person-tokens-create-2026-11-07.md"
tags: [stripe, connect, accounts, api-v2]
---

## December 29, 2026 · Create a person token

`POST /v2/core/accounts/{account_id}/person_tokens` returns a single-use Person Token representing details for creating or updating a Person associated with the specified Accounts v2 Account.

Use a live publishable key in live mode. In a sandbox, use either a secret or a publishable key.

> [!warning] Contradiction
> The request example uses a secret-key placeholder while the response shows `livemode=true`. Follow the explicit live-key requirement. The example does not establish live secret-key acceptance or a general ten-minute token lifetime (lines 7, 12–14, 47–50).

On 2026-11-07, the reference limited secret-key use to test mode and did not clearly address publishable keys in test mode (line 7). On 2026-12-29, it explicitly permits both key types in a sandbox and specifies a live publishable key for live mode (line 7). The example version changed from `2026-10-28.endive` to `2026-12-16.endive` (both captures, line 14). The listed parameters, return type and errors are unchanged (both captures, lines 54–134).

Evidence — [[raw/stripe-api-v2-core-person-tokens-create-2026-12-29|Create a person token, December 29]] · 2026-12-29 lines 7, 12–14, 41–52 and 54–134

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Create a single-use Person Token

`POST /v2/core/accounts/{account_id}/person_tokens` creates a single-use token representing person details for creating or updating a Person associated with Account v2. The prose specifies the application's publishable key for live creation and permits its secret key only in test mode (raw line 7). Publishable-key behavior in test mode is unspecified. The request table marks the listed identity, contact, evidence, terms-of-service, relationship and metadata inputs optional (raw lines 54–120). The endpoint returns a Person Token object (raw lines 122–124).

> [!warning] Contradiction
> The `2026-10-28.endive` request illustrates a secret-key placeholder, while the response shows `livemode=true`. The response illustrates an unused `v2.core.account_person_token` with expiry ten minutes after creation. The prose's mode-specific rules govern the written contract. The example leaves live secret-key acceptance and the general expiry duration unverified (raw lines 7, 11–14, 41–52).

- [[raw/stripe-changelog-clover-2025-11-17-accounts-v2-tokens-2026-11-07]] — 2025-11-17.preview reference. Dated Accounts v2 Account Token and Person Token preview.

## Documented errors

The 400 codes cover guidance to use a newer API version or onboard to Connect (`non_connect_platform_accounts_v2_access_blocked`), direct merchant Connect registration (`platform_registration_required`), and key choice (`token_must_be_created_with_publishable_key`). The 404 is generic `not_found`. The 429 `account_rate_limit_exceeded` describes a configured concurrency limit on account updates (raw lines 126–134).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Account and Person Tokens]]
- [[source-stripe-api-v2-core-person-tokens-object]]
- [[source-stripe-api-v2-core-persons-create|Create a Person on an Accounts v2 Account]]
- [[source-stripe-api-tokens-create-person]] for the v1 Connect Person Token operation.

## Raw Sources

- [[raw/stripe-api-v2-core-person-tokens-create-2026-12-29|December 29, 2026 · Create a person token]]

- [[raw/stripe-api-v2-core-person-tokens-create-2026-11-07|Create a person token API reference]]
