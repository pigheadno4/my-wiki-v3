---
title: "November 2026 Create an Accounts v2 Account Link API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/account-links/create"
raw_files:
  - "stripe-api-v2-core-account-links-create-2026-11-07.md"
tags: [stripe, accounts-v2, account-links, connect, api-reference]
---

## Create a single-use hosted flow

`POST /v2/core/account_links` returns an AccountLink with a single-use URL for a Stripe-hosted flow that collects or updates required information. Supply the Account ID as `account` and a `use_case` containing a type and matching options hash. The options specify which Account configurations the flow covers and any flow-specific collection or redirect options. (Raw lines 5–24 and 50–60.)

The Endive request illustrates `account_onboarding` with nested refresh and return URLs. Its response includes a `recipient` configuration and ten minutes between creation and expiry. These are fixture values, not general defaults. The response also pairs `livemode=true` with a test-looking link fragment, which the capture does not explain. (Raw lines 11–47.)

## Errors

The v2 reference describes HTTP 400 `account_dashboard_not_supported` as the account lacking Dashboard access. The separate 400 errors `accounts_v2_access_blocked` and `configs_must_match_to_use_account_links` describe Accounts v2 disabled for the merchant and a configuration mismatch, respectively. HTTP 404 is `not_found`. The listed 429 `account_rate_limit_exceeded` describes a concurrency limit on updates and gives no separate rule for creating links. (Raw lines 62–70.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Account Links|Accounts v2 Account Links]]
- [[source-stripe-api-account-links-create|Connect Account Links v1 Create]]

## Raw Sources

- [[raw/stripe-api-v2-core-account-links-create-2026-11-07|November 2026 Accounts v2 Create Account Link reference]]
