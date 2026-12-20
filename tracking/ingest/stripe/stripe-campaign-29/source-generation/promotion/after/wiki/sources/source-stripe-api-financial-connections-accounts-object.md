---
title: "Stripe — Financial Connections Account object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/financial_connections/accounts/object"
raw_files:
  - "stripe-changelog-endive-2026-09-30-pending-and-expired-status-added-to-financial-connections-account-numbers-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-06-24-financial-connections-upcoming-deactivations-2026-11-07.md"
  - "stripe-changelog-clover-2025-11-17-tokenized-account-numbers-2026-11-07.md"
  - "stripe-api-financial-connections-accounts-object-2026-11-07.md"
tags: [stripe, api-v1, financial-connections, bank-accounts, permissions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes the `financial_connections.account` object. The nullable `account_holder` identifies the holder. The object also has nullable account numbers and balance data, and a nullable, expandable `ownership` ID (raw lines 38–56 and 88–92).

## Link status and permissions

| Status | Meaning in the reference |
| --- | --- |
| `active` | Stripe can retrieve data from the account. |
| `inactive` | Stripe cannot retrieve data from the account. |
| `disconnected` | The connection ended through the disconnect API or an end-user request. |

The non-live [[source-stripe-api-financial-connections-accounts-refresh|Refresh]] response accompanying the `2026-10-28.endive` request shows both `balance_refresh.status: pending` and top-level `status: pending`. The object enum above does not include top-level `pending`. Treat that value as a fixture discrepancy, with no inferred Account status or transition (object raw lines 109–119, Refresh capture lines 14, 29–32, 38 and 42).

The nullable `permissions` field records grants separately for balances, ownership, payment method creation and transactions. The example shows an active non-live account with empty permissions, null data fields and `us_bank_account` among supported types. An active link or supported payment method type does not by itself establish a grant or payment outcome (raw lines 9–36 and 94–119).

- [[source-stripe-api-financial-connections-sessions-create#January 2026 preview Financial Connections relinking]] — 2026-01-28.preview reference. Dated Financial Connections session relink inputs, returned data and account scope.

- [[source-stripe-api-financial-connections-accounts-object#September 2026 Endive account number pending and expired states]] — 2026-09-30.endive reference. Dated tokenized account-number status and separate account link scope.

### November 2025 Clover tokenized account number lifecycle

The November 17, 2025 Clover changelog describes tokenized account numbers (TANs) as temporary credentials issued by financial institutions for ACH payments and payouts while active. It says subsequent transfers using the bank account fail after expiration or revocation deactivates the TAN. `FinancialConnections.Account.account_numbers` reports expiration information and whether a number is tokenized. `financial_connections.account.account_numbers_updated` flags account-number information changes, and `financial_connections.account.upcoming_account_number_expiry` flags approaching expiry. Stripe suggests prompting the customer to reconnect in advance. The note supplies no lead time, delivery order, reactivation rule or outcome for reconnection. (November changelog lines 9–18 and 32–38.)

For payments and top-ups, `tokenized_account_number_deactivated` is a [[source-stripe-api-payment-methods-object#Overview|PaymentMethod]] `us_bank_account.status_details.blocked.reason`. The note points to `payment_method.automatically_updated` for notice of blocking. For payouts, the same literal value is an external [[raw/stripe-api-external-account-bank-accounts-object-2026-11-07|Bank Account]] `status`, with `account.external_account.updated` as the event route. These are different fields on different resources. The REST enum table includes ConfirmationToken payment-method preview and PaymentMethod blocked-reason labels, both linking to ConfirmationToken object anchors. The two Financial Connections event names are listed for the Event and webhook endpoint Create/Update labels, with both operation labels linking to the Update `enabled_events` anchor. SDK bindings vary, and the direct REST upgrade uses `Stripe-Version: 2025-11-17.clover`. See [[source-stripe-api-events-types#Trigger distinctions|the v1 event catalog]] for event navigation. (Lines 20–30 and 42–104.)

### September 2026 Endive account number pending and expired states

The September 30, 2026 Endive release adds `pending` and `expired` to `FinancialConnections.Account.account_numbers[].status`, alongside `transactable` and `deactivated`. A `pending` tokenized number has been created but is not yet available for transfers. An `expired` tokenized number can no longer be used. Only `transactable` permits the account number to be used for transfers. Update readers to handle both added values (changelog raw lines 9–28).

This is the nested account number status. The top-level [[#Link status and permissions|Account status]] and the earlier PaymentMethod and external Bank Account fields have separate scopes. The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 72–79). The note gives no transition timing, transfer failure shape or event delivery contract.

### June 2026 Dahlia upcoming Financial Connections deactivations

The June 24, 2026 Dahlia changelog adds `status_details.active` to the Financial Connections Account response. It names `expected_deactivation_date`, `cause` and `action` as details about when and why the Account is expected to become `inactive`. The REST change table lists `status_details` on the Account object and direct REST upgrade uses `Stripe-Version: 2026-06-24.dahlia` (changelog raw lines 9–21 and 67–74).

Stripe mentions webhooks and gives prompting a user to reauthenticate as an example of acting on the information. The June capture leaves event names, delivery timing, field formats, nullability, action and cause values, and reauthentication outcome unspecified. See [[source-stripe-api-financial-connections-accounts#Account and refresh events|Account lifecycle and webhook routes]], the separate [[#November 2025 Clover tokenized account number lifecycle|tokenized account number lifecycle]] above, and [[source-stripe-api-changelog#Named release families and preview companions|API changelog navigation]] (changelog raw lines 9–13).

## Data refresh

`balance_refresh`, `ownership_refresh` and `transaction_refresh` are nullable and describe the latest respective attempts. The nullable `subscriptions` records requested recurring refresh subscriptions and lists `transactions` as a supported subscription. `supported_payment_method_types` separately lists `link` and `us_bank_account` as types that can be created from an account (raw lines 52–56, 88–92 and 158–174).

## Related

- [[source-stripe-api-financial-connections-accounts]] — Account lifecycle and events.
- [[source-stripe-api-financial-connections-accounts-disconnect]], [[source-stripe-api-financial-connections-accounts-refresh]] and [[source-stripe-api-financial-connections-accounts-subscribe]] — separate operations.
- [[stripe-ach-direct-debit#Verification]] and [[source-stripe-ach-accept-payment]] — distinct ACH linking and permission context.

## Raw Sources

- [[raw/stripe-changelog-endive-2026-09-30-pending-and-expired-status-added-to-financial-connections-account-numbers-2026-11-07|September 2026 Endive account number pending and expired states]]
- [[raw/stripe-changelog-dahlia-2026-06-24-financial-connections-upcoming-deactivations-2026-11-07|June 2026 Dahlia upcoming Financial Connections deactivations changelog]]
- [[raw/stripe-changelog-clover-2025-11-17-tokenized-account-numbers-2026-11-07|November 17, 2025 Clover tokenized account number lifecycle changelog]]
- [[raw/stripe-api-financial-connections-accounts-object-2026-11-07|Financial Connections Account object, captured 2026-11-07]]
