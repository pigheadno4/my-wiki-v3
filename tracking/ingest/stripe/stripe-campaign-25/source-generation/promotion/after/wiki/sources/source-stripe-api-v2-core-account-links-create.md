---
title: "November 2026 Create an Accounts v2 Account Link API"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/account-links/create"
raw_files:
  - "stripe-changelog-basil-2025-07-30-enable-v2-account-links-api-for-connect-2026-11-07.md"
  - "stripe-api-v2-core-account-links-create-2026-11-07.md"
tags: [stripe, accounts-v2, account-links, connect, api-reference]
---

## Create a single-use hosted flow

`POST /v2/core/account_links` returns an AccountLink with a single-use URL for a Stripe-hosted flow that collects or updates required information. Supply the Account ID as `account` and a `use_case` containing a type and matching options hash. The options specify which Account configurations the flow covers and any flow-specific collection or redirect options. (Raw lines 5–24 and 50–60.)

The Endive request illustrates `account_onboarding` with nested refresh and return URLs. Its response includes a `recipient` configuration and ten minutes between creation and expiry. These are fixture values, not general defaults. The response also pairs `livemode=true` with a test-looking link fragment, which the capture does not explain. (Raw lines 11–47.)

### July 2025 preview Connect Account Links

The July 30, 2025 changelog adds native Account Links v2 onboarding for connected accounts created with Accounts v2. Optional `collection_options.fields` selects only current requirements (`currently_due`) or current and eventual requirements (`eventually_due`). The note gives `currently_due` as the default when `collection_options` is omitted. `collection_options.future_requirements` controls collection of future requirements and defaults to `omit`. (Changelog raw lines 9–14 and 22–24.)

The REST rows add `collection_options` for `use_case.account_onboarding` and `use_case.account_update` on Create and the Account Link object. On both request and object branches, `configurations` expands from `recipient` only to `customer`, `merchant`, `recipient` and `storer`. SDK tables describe their own bindings. PHP lists no binding change. The direct header is `Stripe-Version: 2025-07-30.preview`. (Changelog raw lines 26–36, 38–100 and 102–111.)

The note renames `v2.core.account_link.completed` to `v2.core.account_link.returned`, says existing integrations will not break, and directs integrations to subscribe to the new event for this change. It separately says the API has no breaking changes. This notice supplies no event trigger or onboarding completion result. See the [[source-stripe-api-changelog#Named release families and preview companions|release navigation]] and the separately dated [[source-stripe-api-v2-core-events-event-types|v2 thin event catalog]]. (Changelog raw lines 16–20.)

## Errors

The v2 reference describes HTTP 400 `account_dashboard_not_supported` as the account lacking Dashboard access. The separate 400 errors `accounts_v2_access_blocked` and `configs_must_match_to_use_account_links` describe Accounts v2 disabled for the merchant and a configuration mismatch, respectively. HTTP 404 is `not_found`. The listed 429 `account_rate_limit_exceeded` describes a concurrency limit on updates and gives no separate rule for creating links. (Raw lines 62–70.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Account Links|Accounts v2 Account Links]]
- [[source-stripe-api-account-links-create|Connect Account Links v1 Create]]

## Raw Sources

- [[raw/stripe-changelog-basil-2025-07-30-enable-v2-account-links-api-for-connect-2026-11-07|July 30, 2025 preview Connect Account Links changelog]]
- [[raw/stripe-api-v2-core-account-links-create-2026-11-07|November 2026 Accounts v2 Create Account Link reference]]
