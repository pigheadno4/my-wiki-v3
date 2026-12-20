---
title: "Stripe Financial Connections Inactive Accounts"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/inactive-accounts"
raw_files:
  - "stripe-financial-connections-inactive-accounts-2026-11-07.md"
tags: [stripe, financial-connections, webhooks]
---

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

- [[raw/stripe-financial-connections-inactive-accounts-2026-11-07|November 2026 capture]]
