---
title: "Stripe Financial Connections Inactive Accounts"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/inactive-accounts"
raw_files:
  - "stripe-financial-connections-inactive-accounts-2026-12-29.md"
  - "stripe-financial-connections-inactive-accounts-2026-11-07.md"
tags: [stripe, financial-connections, webhooks]
---

## December 29, 2026 · Manage inactive Financial Connections accounts

Use the Dashboard’s **Deactivation date** filter to find linked Financial Connections accounts by estimated deactivation date. Tokenized account numbers have a separate `expected_expiry_date`.

- After `financial_connections.account.deactivated`, check `status_details.inactive.action`. Prompt the customer to authenticate again for `relink_required`. An action of `none` means the account cannot currently be repaired. A closed account must first be reopened by the customer.
- An empty `status_details.active` means Stripe has no forecast. Stripe sets the active action to `relink_required` when relinking is expected to meaningfully change the estimate. The `financial_connections.account.upcoming_deactivation` webhook gives 30 days’ notice to suggest relinking or connecting a new account. For institution-wide prompts, use the Authorization’s active metadata and `financial_connections.authorization.upcoming_deactivation` instead.

The 2026-11-07 guide went directly from forecast fields to advance notification (lines 116–124). The 2026-12-29 guide adds the Dashboard filter and distinguishes account deactivation from tokenized account number expiry (lines 118–128). The Python client and retrieval examples move from `2026-10-28.preview` to `2026-12-16.preview` (November lines 48, 91–93 and December lines 48, 93–95). The relink conditions and 30-day guidance remain unchanged.

Evidence — [[raw/stripe-financial-connections-inactive-accounts-2026-12-29|Manage inactive Financial Connections accounts, December 29]] · Lines 22–23 for Bank of America reauthentication and migration, 27–36 and 71–85 for inactive accounts, 118–128 for forecasts, Dashboard filtering and notification scope.

Related — [[stripe]] · [[stripe-financial-connections]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Financial Connections inactive accounts

This guide covers recovering access to linked accounts and acting on forecasts before access is interrupted. An account can become inactive after OAuth token expiry, changed institution or customer authentication, revoked access or account closure.

### Responding after deactivation

The `financial_connections.account.deactivated` webhook reports that the account became inactive. You can also retrieve the Account and inspect `status` and `status_details.inactive`. The `cause` field gives a high-level reason. The preview retrieval example uses `status: inactive` and `cause: access_expired`. When `action` is `relink_required`, prompt the customer to complete the authentication flow. An action of `none` means there is no repair action for that account under its current conditions.

The sample retrieval and client specify `2026-10-28.preview`. The sample handler suggests checking that the event destination uses the most recent public preview API version when `status_details` is missing.

### Acting on a forecast

An empty `status_details.active` subhash means Stripe has no future-deactivation information for that account. When present, `expected_deactivation_date` is an estimate and `cause` describes why Stripe expects inactivity. Stripe sets the active `action` to `relink_required` when it expects completing relink to change the estimate meaningfully. For time-based OAuth expiry, the guide gives a 30-day relink-prompt window.

The `financial_connections.account.upcoming_deactivation` webhook is described as notifying 30 days before expected deactivation, giving users time to relink or connect a new account. An integration prompting at the institution level can instead inspect the Authorization’s `status_details.active` and listen for `financial_connections.authorization.upcoming_deactivation`.

### Bank of America examples in this capture

The bank table lists one-year authentication expiration for all Bank of America accounts. A separate row describes that bank’s API migration. It says accounts linked before July 1, 2025 would be affected on August 1, 2026, those linked from July 1, 2025 through April 17, 2026 on a rolling basis, and connections linked after April 17, 2026 would be unaffected by the migration.

## Related Pages

- [[stripe]]
- [[source-stripe-api-financial-connections-accounts#July 2026 Dahlia Financial Connections deactivation notifications]]
- [[source-stripe-api-financial-connections-accounts-object#June 2026 Dahlia upcoming Financial Connections deactivations]]
- [[source-stripe-api-financial-connections-sessions-create#January 2026 preview Financial Connections relinking]]

## Raw Sources

- [[raw/stripe-financial-connections-inactive-accounts-2026-12-29|December 29, 2026 · Manage inactive Financial Connections accounts]]

- [[raw/stripe-financial-connections-inactive-accounts-2026-11-07|November 2026 capture]]
