---
title: "November 2026 Create an Accounts v2 Account Link API"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/account-links/create"
raw_files:
  - "stripe-changelog-endive-2026-09-30-removes-configurations-parameter-from-v2-core-account-links-api-2026-11-07.md"
  - "stripe-changelog-basil-2025-07-30-enable-v2-account-links-api-for-connect-2026-11-07.md"
  - "stripe-api-v2-core-account-links-create-2026-11-07.md"
tags: [stripe, accounts-v2, account-links, connect, api-reference]
---

## Create a single-use hosted flow

`POST /v2/core/account_links` returns an AccountLink with a single-use URL for a Stripe-hosted flow that collects or updates required information. Supply the Account ID as `account` and a `use_case` containing a type and matching options hash. The options specify which Account configurations the flow covers and any flow-specific collection or redirect options. (Raw lines 5–24 and 50–60.)

- [[source-stripe-api-v2-core-account-links-create#September 2026 Endive Account Link configurations removal]] — September Endive removes the configurations input, while the later captured Create documentation retains the prose and response fixture described here.

The Endive request illustrates `account_onboarding` with nested refresh and return URLs. Its response includes a `recipient` configuration and ten minutes between creation and expiry. These are fixture values, not general defaults. The response also pairs `livemode=true` with a test-looking link fragment, which the capture does not explain. (Raw lines 11–47.)

- [[source-stripe-connect-marketplace-tasks-onboard#November 2026 Connect Marketplace onboarding]] — Dated Marketplace onboarding, account readiness and embedded or hosted paths.

### July 2025 preview Connect Account Links

The July 30, 2025 changelog adds native Account Links v2 onboarding for connected accounts created with Accounts v2. Optional `collection_options.fields` selects only current requirements (`currently_due`) or current and eventual requirements (`eventually_due`). The note gives `currently_due` as the default when `collection_options` is omitted. `collection_options.future_requirements` controls collection of future requirements and defaults to `omit`. (Changelog raw lines 9–14 and 22–24.)

The REST rows add `collection_options` for `use_case.account_onboarding` and `use_case.account_update` on Create and the Account Link object. On both request and object branches, `configurations` expands from `recipient` only to `customer`, `merchant`, `recipient` and `storer`. SDK tables describe their own bindings. PHP lists no binding change. The direct header is `Stripe-Version: 2025-07-30.preview`. (Changelog raw lines 26–36, 38–100 and 102–111.)

The note renames `v2.core.account_link.completed` to `v2.core.account_link.returned`, says existing integrations will not break, and directs integrations to subscribe to the new event for this change. It separately says the API has no breaking changes. This notice supplies no event trigger or onboarding completion result. See the [[source-stripe-api-changelog#Named release families and preview companions|release navigation]] and the separately dated [[source-stripe-api-v2-core-events-event-types|v2 thin event catalog]]. (Changelog raw lines 16–20.)

### September 2026 Endive Account Link configurations removal

From `2026-09-30.endive`, Accounts v2 Account Link Create rejects the `configurations` input in `use_case.account_onboarding` and `use_case.account_update`. It previously accepted a list such as customer, merchant, or recipient. Stripe says it now decides which configurations need onboarding. Remove the input before upgrading. The REST change row separately lists both Create request branches and both returned AccountLink branches. The direct REST upgrade pins `Stripe-Version: 2026-09-30.endive`. The changelog gives no selection algorithm, exact HTTP status or error code for the removed field, or observed hosted-flow result (September changelog raw lines 9–25 and 69–78).

> [!warning] Contradiction
> The November Create capture pins its request example to `2026-10-28.endive` and omits `configurations` in the example request. Its paired response still includes `use_case.account_onboarding.configurations: ["recipient"]`, while its parameter prose still describes the options as specifying which Account configurations the flow covers. Keep the request example, response fixture, prose, and the September table’s returned-object removal as dated evidence. The sources leave actual response behavior unresolved (November Create raw lines 11–24, 27–48 and 50–60, and September changelog raw line 25).

See [[#Errors|the separate Create error reference]] for the documented `configs_must_match_to_use_account_links` configuration-mismatch error. The September notice gives no evidence that it is the removed-input error. See [[stripe-accounts-v2#Account Links|Accounts v2 Account Links]] for the hosted flow route (November Create raw lines 62–70 and September changelog raw lines 13–17).

- [[source-stripe-connect-marketplace-quickstart#November 2026 Connect Marketplace quickstart]] — The unversioned November Marketplace Account Link examples still send the input this dated Create rule removes.

## Errors

The v2 reference describes HTTP 400 `account_dashboard_not_supported` as the account lacking Dashboard access. The separate 400 errors `accounts_v2_access_blocked` and `configs_must_match_to_use_account_links` describe Accounts v2 disabled for the merchant and a configuration mismatch, respectively. HTTP 404 is `not_found`. The listed 429 `account_rate_limit_exceeded` describes a concurrency limit on updates and gives no separate rule for creating links. (Raw lines 62–70.)

- [[source-stripe-api-v2-core-account-links-create#September 2026 Endive Account Link configurations removal]] — 2026-09-30.endive reference. Dated Account Link configurations migration and separate errors.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Account Links|Accounts v2 Account Links]]
- [[source-stripe-api-account-links-create|Connect Account Links v1 Create]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-09-30-removes-configurations-parameter-from-v2-core-account-links-api-2026-11-07|September 30, 2026 Endive Account Link configurations removal changelog]]
- [[raw/stripe-changelog-basil-2025-07-30-enable-v2-account-links-api-for-connect-2026-11-07|July 30, 2025 preview Connect Account Links changelog]]
- [[raw/stripe-api-v2-core-account-links-create-2026-11-07|November 2026 Accounts v2 Create Account Link reference]]
