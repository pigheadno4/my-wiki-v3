---
title: "November 2026 Create an Accounts v2 Account Token API"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/account-tokens/create"
raw_files:
  - "stripe-api-v2-core-account-tokens-create-2026-12-29.md"
  - "stripe-api-v2-core-account-tokens-create-2026-11-07.md"
tags: [stripe, accounts-v2, account-tokens, connect, api-reference]
---

## December 29, 2026 · Create an account token

`POST /v2/core/account_tokens` returns an Account Token that you can pass to Accounts v2 to create or update an account without sending its data through your server. Use a live publishable key in live mode and either a secret or publishable key in a sandbox.

> [!warning] Contradiction
> The request example uses a secret key while the response shows `livemode=true`. Follow the explicit live publishable key requirement for live creation. The example’s ten-minute lifetime does not establish a universal expiration period. (Lines 7, 12–14 and 40–43.)

On 2026-11-07, Stripe specified the application’s publishable key for live mode and allowed either key type in test mode (line 7). On 2026-12-29, Stripe explicitly specified a live publishable key and described the same key choice for a sandbox (line 7). The example version changed from `2026-10-28.endive` to `2026-12-16.endive` (both line 14). The listed inputs, return type and errors were unchanged (both lines 47–73).

Evidence — [[raw/stripe-api-v2-core-account-tokens-create-2026-12-29|Create an account token, December 29]] · Create an account token, line 7. Request and Response, lines 12–14 and 34–45. Parameters, Returns and Error Codes, lines 47–73.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Create an Account Token for Accounts v2

`POST /v2/core/account_tokens` returns an Account Token that can be passed to Accounts v2 to create or update an account without sending its underlying data through your server. The documented inputs are optional contact email, contact phone, display name and identity. Use your application's publishable key in live mode. Test mode accepts either the secret or publishable key. (Raw lines 5–7 and 47–63.)

> [!warning] Contradiction
> The Endive request uses a secret-key placeholder and the response shows `livemode=true`, contrary to the stated live-mode publishable-key requirement. The response illustrates an unused token and a ten-minute lifetime. The capture does not reconcile the request/response pairing or establish a universal expiration period. (Raw lines 7, 11–14 and 34–45.)

- [[raw/stripe-changelog-clover-2025-11-17-accounts-v2-tokens-2026-11-07]] — 2025-11-17.preview reference. Dated Accounts v2 Account Token and Person Token preview.

- [[raw/stripe-changelog-clover-2025-12-15-account-tokens-identity-optional-2026-11-07]] — 2025-12-15.preview reference. Dated preview optional Account Token Create identity.

- [[raw/stripe-changelog-clover-2026-01-28-accounts-contact-phone-2026-11-07]] — 2026-01-28.clover reference. Dated Accounts v2 contact_phone field and exact token and account scopes.

- [[raw/stripe-changelog-clover-2026-01-28-accounts-v2-registration-date-2026-11-07]] — 2026-01-28.clover reference. Dated Account and Account Token registration date coverage.

- [[source-stripe-api-v2-core-accounts-object#July 2026 Dahlia Singapore Accounts v2 additional addresses]] — 2026-07-29.dahlia reference. Dated Singapore onboarding additional address fields.

## Errors

The 400 errors cover blocked v2 access for a non-Connect platform, required Connect registration, and a token that must be created with a publishable key. The capture also lists 404 `not_found` and 429 `account_rate_limit_exceeded`. The rate error describes concurrency on updates and supplies no separate token-creation limit. (Raw lines 65–73.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Account and Person Tokens|Accounts v2 Account and Person Tokens]]
- [[source-stripe-api-v2-core-account-tokens-object|Accounts v2 Account Token Object]]
- [[source-stripe-api-tokens-create-account|Connect Account Token v1 Create]]

## Raw Sources

- [[raw/stripe-api-v2-core-account-tokens-create-2026-12-29|December 29, 2026 · Create an account token]]

- [[raw/stripe-api-v2-core-account-tokens-create-2026-11-07|November 2026 Accounts v2 Create Account Token reference]]
