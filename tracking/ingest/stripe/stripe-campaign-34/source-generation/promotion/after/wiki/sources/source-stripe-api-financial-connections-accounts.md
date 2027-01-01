---
title: "Stripe — Financial Connections Accounts API overview"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/api/financial_connections/accounts"
raw_files:
  - "stripe-financial-connections-webhooks-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-07-29-financial-connections-deactivation-event-notifications-2026-11-07.md"
  - "stripe-api-financial-connections-accounts-2026-11-07.md"
tags: [stripe, api-v1, financial-connections, bank-accounts, webhooks]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] capture defines a Financial Connections Account as an account outside Stripe for which access has been granted to some degree. The granted scope depends on the relevant integration; the family page does not enumerate access permissions (raw line 71).

- [[source-stripe-financial-connections#November 2026 Stripe Financial Connections overview]] — Financial Connections product availability, use cases and integration access.

- [[raw/stripe-financial-connections-other-data-powered-products-2026-11-07]] — Financial Connections data-powered product variant navigation.

## Operations

The collection `/v1/financial_connections/accounts` serves List. Under `/{id}`, the family maps Retrieve and the `disconnect`, `refresh`, `subscribe` and `unsubscribe` actions (raw lines 7–31).

- [[source-stripe-api-financial-connections-accounts-list]] — list Accounts.
- [[source-stripe-api-financial-connections-accounts-disconnect]] — disconnect an Account.
- [[source-stripe-api-financial-connections-accounts-refresh]] and [[source-stripe-api-financial-connections-accounts-subscribe]] — request or subscribe to data refresh.
- [[source-stripe-api-financial-connections-accounts-object]] — Account fields and statuses.

## Account and refresh events

The `financial_connections.account.deactivated` and `.reactivated` events track `active → inactive` and `inactive → active` respectively. `.disconnected` marks disconnection. Expected deactivation-date changes, upcoming deactivation and upcoming account number expiry have separate events (raw lines 35–51 and 62–69).

The `.refreshed_balance`, `.refreshed_ownership` and `.refreshed_transactions` events occur when their respective refresh status moves from `pending` to either `succeeded` or `failed`. Check the relevant status before relying on updated data (raw lines 53–60). The family gives no refresh retry or timing contract. See [[source-stripe-api-events-types]] for the dated v1 snapshot catalog and [[stripe-ach-direct-debit#Verification|ACH verification]] for bank linking.

- [[source-stripe-api-financial-connections-accounts-object#June 2026 Dahlia upcoming Financial Connections deactivations]] — 2026-06-24.dahlia reference. Dated upcoming deactivation readback and lifecycle boundary.

- [[source-stripe-financial-connections-ownership#November 2026 Financial Connections account ownership]] — Ownership data permissions, refreshes and owner selection scope.

- [[source-stripe-financial-connections-transactions#November 2026 Financial Connections transactions]] — Transaction data subscriptions, refreshes, reading and retrieval scope.

### July 2026 Dahlia Financial Connections deactivation notifications

The July 29, 2026 Dahlia changelog lists four Financial Connections webhook events. The first pair of triggers concerns setting or updating the expected date. The advance warning is sent 30 days before expected `inactive` status. Each event carries the corresponding resource (changelog raw lines 9–14).

| Event type | Trigger and payload |
| --- | --- |
| `financial_connections.account.expected_deactivation_date_updated` | Expected date set or updated. Updated Account. |
| `financial_connections.account.upcoming_deactivation` | 30 days before expected inactivity. Relevant Account. |
| `financial_connections.authorization.expected_deactivation_date_updated` | Expected date set or updated. Updated Authorization. |
| `financial_connections.authorization.upcoming_deactivation` | 30 days before expected inactivity. Relevant Authorization. |

REST lists the Authorization resource, all four values on `Event.type` and WebhookEndpoint Create and Update `enabled_events`, and the respective Account and Authorization event types. The SDK coverage differs. Direct REST upgrade uses `Stripe-Version: 2026-07-29.dahlia` (changelog raw lines 22–127 and 131–138).

Stripe gives asking users to reauthenticate as an example of acting on advance warning. The note gives no scheduling edge cases, delivery guarantees, reauthentication result or actual deactivation outcome. See the [[source-stripe-api-financial-connections-accounts-object#June 2026 Dahlia upcoming Financial Connections deactivations|separate June account readback]], the [[source-stripe-api-financial-connections-accounts-object#November 2025 Clover tokenized account number lifecycle|tokenized account number lifecycle]], [[source-stripe-api-events-types#Trigger distinctions|v1 event trigger distinctions]] and [[source-stripe-api-changelog#Named release families and preview companions|API changelog navigation]] (changelog raw line 18).

- [[source-stripe-financial-connections-inactive-accounts#November 2026 Financial Connections inactive accounts]] — Inactive account notifications, readback and relink guidance.

### November 2026 Financial Connections webhook handling

After Account collection, the November guide describes `financial_connections.account.created` once per newly linked Account, including one event for each Account when several are linked. `financial_connections.account.deactivated` reports the move from active to inactive, which a refresh can detect after the bank connection breaks. Inactive Accounts cannot start data refreshes, but previously refreshed data remains available. `financial_connections.account.reactivated` reports the move back to active and permits new refreshes. `financial_connections.account.disconnected` reports disconnection (raw lines 9–24).

The separate balance, ownership and transaction refresh events mark completion. Check their respective refresh state for outcome as described above. For the Account’s forecast, `financial_connections.account.upcoming_deactivation` reports an expected deactivation 30 days away. The November guide explicitly includes removal as well as an update of the Account’s expected deactivation date under `financial_connections.account.expected_deactivation_date_updated`. These are Account triggers, distinct from the Authorization and tokenized account number events. The guide specifies no delivery order, retry behavior or retention interval (raw lines 22–34).

See [[source-stripe-financial-connections-inactive-accounts#November 2026 Financial Connections inactive accounts|operational deactivation guidance]] and [[source-stripe-api-financial-connections-accounts-disconnect#November 2026 Financial Connections disconnections|account disconnection guidance]].

## Related raw API references

- [[raw/stripe-api-financial-connections-accounts-retrieve-2026-11-07|Retrieve an Account]]
- [[raw/stripe-api-financial-connections-accounts-unsubscribe-2026-11-07|Unsubscribe from data refreshes for an Account]]

## Raw Sources

- [[raw/stripe-financial-connections-webhooks-2026-11-07|November 2026 capture]]

- [[raw/stripe-changelog-dahlia-2026-07-29-financial-connections-deactivation-event-notifications-2026-11-07|July 2026 Dahlia Financial Connections deactivation notifications changelog]]
- [[raw/stripe-api-financial-connections-accounts-2026-11-07|Financial Connections Accounts, captured 2026-11-07]]
