---
title: "Stripe — Financial Connections Account object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/financial_connections/accounts/object"
raw_files:
  - "stripe-financial-connections-tokenized-account-numbers-2026-12-29.md"
  - "stripe-financial-connections-tokenized-account-numbers-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-pending-and-expired-status-added-to-financial-connections-account-numbers-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-06-24-financial-connections-upcoming-deactivations-2026-11-07.md"
  - "stripe-changelog-clover-2025-11-17-tokenized-account-numbers-2026-11-07.md"
  - "stripe-api-financial-connections-accounts-object-2026-11-07.md"
tags: [stripe, api-v1, financial-connections, bank-accounts, permissions]
---

## December 29, 2026 · Manage bank accounts with Tokenized Account Numbers

After a tokenized account number (TAN) expires or is deactivated, Stripe automatically updates the existing ACH Direct Debit `PaymentMethod` or payout External Bank Account when the customer relinks the same Financial Connections account. If the customer links a different account, create a new object for the applicable flow.

- Check `account_numbers[].identifier_type` for `tokenized_account_number` and use the Financial Connections Account’s real `last4` for customer recognition. An active account can still have an unusable TAN (lines 49–57 and 98).
- In `2026-09-30.endive` and later, a `pending` TAN allows account setup and on-Stripe ACH payment confirmation. For off-Stripe ACH, wait for `financial_connections.account.account_numbers_updated` and verify `transactable`. Don’t ask the customer to relink a pending TAN. Earlier versions report pending as `transactable` and expired as `deactivated`. For those versions, wait 90 minutes after US Bank or PNC TAN issuance before off-Stripe submission (lines 87–98 and 107–118).
- Configure a webhook endpoint. For ACH Direct Debit, check `payment_method.automatically_updated` and `payment_method.us_bank_account.status_details.blocked.reason`. For payouts, check `account.external_account.updated` and the External Bank Account’s `status`. Both fields use `tokenized_account_number_deactivated` for affected objects. Stripe can block ACH confirmation with `bank_account_unusable` before network submission. If the customer is present, collect a different payment method. Off-Stripe failures can surface later (lines 120–150).
- Where a bank sets expiry, inspect `expected_expiry_date` and listen for `financial_connections.account.upcoming_account_number_expiry` 30 days beforehand. See lines 152–160 for bank-specific revocation, consent periods, activation delays and rollout dates (lines 102–105 and 152–160).
- PNC temporarily applied time-based expiration to TANs issued after August 18 and before September 9, 2024. The guide separately reports some PNC account expirations between August 18 and September 9, 2025, followed by a pause in one-year rolling expirations. It does not identify whether those expirations involved the same TANs. Time-based expiration might resume (lines 100 and 159).

On November 7, 2026, the guide instructed integrations to create a `PaymentMethod` or External Bank Account after either relinking or linking a different account (lines 140 and 150). On December 29, 2026, it distinguishes automatic updates by Stripe after same-account relinking from creation by the integration after linking a different account (lines 140 and 150). This clarifies when to create a replacement without establishing when Stripe introduced automatic updates. The request example renames its account ID placeholder and the bank table consolidates rows without changing the endpoint or bank rules (November 7 lines 60 and 152–170, December 29 lines 60 and 152–160).

Evidence — [[raw/stripe-financial-connections-tokenized-account-numbers-2026-12-29|Manage bank accounts with Tokenized Account Numbers, December 29]] · December 29, 2026 lines 87–118 for TAN status and activation, 120–140 for ACH Direct Debit recovery, 142–150 for payout recovery and 152–160 for bank-specific conditions.

Related — [[stripe]] · [[stripe-financial-connections]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[source-stripe-financial-connections-relink#November 2026 Financial Connections relink route selection]] — Relink eligibility, hosted and API route selection and account-state guidance.

- [[source-stripe-financial-connections-relink-api-data-products#November 2026 Financial Connections relink for data products]] — Data product relink sessions, identity and permission restoration.

- [[source-stripe-financial-connections-relink-api-payments-or-payouts#November 2026 Financial Connections relink for payments or payouts]] — Relink flows to restore payment or payout account access.

- [[source-stripe-financial-connections-testing#November 2026 Financial Connections testing]] — Financial Connections test environments, verification fixtures and webhook scope.

### November 2025 Clover tokenized account number lifecycle

The November 17, 2025 Clover changelog describes tokenized account numbers (TANs) as temporary credentials issued by financial institutions for ACH payments and payouts while active. It says subsequent transfers using the bank account fail after expiration or revocation deactivates the TAN. `FinancialConnections.Account.account_numbers` reports expiration information and whether a number is tokenized. `financial_connections.account.account_numbers_updated` flags account-number information changes, and `financial_connections.account.upcoming_account_number_expiry` flags approaching expiry. Stripe suggests prompting the customer to reconnect in advance. The note supplies no lead time, delivery order, reactivation rule or outcome for reconnection. (November changelog lines 9–18 and 32–38.)

For payments and top-ups, `tokenized_account_number_deactivated` is a [[source-stripe-api-payment-methods-object#Overview|PaymentMethod]] `us_bank_account.status_details.blocked.reason`. The note points to `payment_method.automatically_updated` for notice of blocking. For payouts, the same literal value is an external [[raw/stripe-api-external-account-bank-accounts-object-2026-11-07|Bank Account]] `status`, with `account.external_account.updated` as the event route. These are different fields on different resources. The REST enum table includes ConfirmationToken payment-method preview and PaymentMethod blocked-reason labels, both linking to ConfirmationToken object anchors. The two Financial Connections event names are listed for the Event and webhook endpoint Create/Update labels, with both operation labels linking to the Update `enabled_events` anchor. SDK bindings vary, and the direct REST upgrade uses `Stripe-Version: 2025-11-17.clover`. See [[source-stripe-api-events-types#Trigger distinctions|the v1 event catalog]] for event navigation. (Lines 20–30 and 42–104.)

- [[source-stripe-api-financial-connections-accounts-object#November 2026 Financial Connections tokenized account numbers]] — Tokenized number statuses, ACH handling and lifecycle qualifications.

### September 2026 Endive account number pending and expired states

The September 30, 2026 Endive release adds `pending` and `expired` to `FinancialConnections.Account.account_numbers[].status`, alongside `transactable` and `deactivated`. A `pending` tokenized number has been created but is not yet available for transfers. An `expired` tokenized number can no longer be used. Only `transactable` permits the account number to be used for transfers. Update readers to handle both added values (changelog raw lines 9–28).

This is the nested account number status. The top-level [[#Link status and permissions|Account status]] and the earlier PaymentMethod and external Bank Account fields have separate scopes. The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 72–79). The note gives no transition timing, transfer failure shape or event delivery contract.

### November 2026 Financial Connections tokenized account numbers

The November guide describes tokenized account numbers (TANs) as temporary institution-issued account and routing credentials for ACH and payouts while available. Each authorization yields a new pair. Use the Account’s real `last4` in customer-facing UI. `account_numbers[].identifier_type` is `tokenized_account_number` for a TAN and `account_number` for a real number (raw lines 9–18, 22–43 and 49–57).

In `2026-09-30.endive` and later, per-number `status` can be `pending`, `transactable`, `deactivated` or `expired`. The Account can stay active for data refresh while its TAN is deactivated or expired. `financial_connections.account.account_numbers_updated` reports changes to per-number status or `expected_expiry_date`. When a bank sets expiry, `financial_connections.account.upcoming_account_number_expiry` is sent 30 days before it (raw lines 87–105).

A pending TAN can be saved and used to create a PaymentMethod or set up a mandate. On Stripe, ACH payment confirmation can proceed while Stripe handles the activation delay. Off Stripe, wait for the update event and `transactable` before submitting the transfer. Earlier API versions show pending as transactable and expired as deactivated. For those versions the guide calls for a 90-minute off-Stripe wait after US Bank or PNC TAN issuance (raw lines 107–118).

For ACH Direct Debit, look for `payment_method.automatically_updated` and `payment_method.us_bank_account.status_details.blocked.reason=tokenized_account_number_deactivated`. Stripe can return `bank_account_unusable` at confirmation before network submission. Off-Stripe processing can fail downstream even if the processor does not reject submission. Relink or link another account and create a PaymentMethod. For payouts, use `account.external_account.updated` and External Bank Account `status=tokenized_account_number_deactivated`, then relink or link another account and create an External Bank Account (raw lines 120–150).

The dated bank table describes Chase revocation and consent periods of six months, one year or always. The rollout ran from August 21 to November 2, 2026, with pre-August 21 connections exempt from time limits unless reconnected after August 21. It describes PNC revocation and a new TAN activation delay of up to 45 minutes for accounts linked after August 18, 2024. Separately, the prose refers to some PNC expirations August 18–September 9, 2025 and a pause to rolling expiration, while the bank table refers to temporary time-based expiry for TANs issued after August 18 and before September 9, 2024. The guide gives no reconciled timeline. The table describes US Bank TANs as non-expiring and non-revocable, with activation up to 45 minutes and all accounts linked after April 30, 2026 covered following a phased rollout (raw lines 100 and 152–170).

See [[source-stripe-financial-connections-relink#November 2026 Financial Connections relink route selection|relink route selection]] and [[source-stripe-financial-connections-testing#Tokenized account number fixtures|sandbox TAN fixtures]].

### June 2026 Dahlia upcoming Financial Connections deactivations

The June 24, 2026 Dahlia changelog adds `status_details.active` to the Financial Connections Account response. It names `expected_deactivation_date`, `cause` and `action` as details about when and why the Account is expected to become `inactive`. The REST change table lists `status_details` on the Account object and direct REST upgrade uses `Stripe-Version: 2026-06-24.dahlia` (changelog raw lines 9–21 and 67–74).

Stripe mentions webhooks and gives prompting a user to reauthenticate as an example of acting on the information. The June capture leaves event names, delivery timing, field formats, nullability, action and cause values, and reauthentication outcome unspecified. See [[source-stripe-api-financial-connections-accounts#Account and refresh events|Account lifecycle and webhook routes]], the separate [[#November 2025 Clover tokenized account number lifecycle|tokenized account number lifecycle]] above, and [[source-stripe-api-changelog#Named release families and preview companions|API changelog navigation]] (changelog raw lines 9–13).

- [[source-stripe-financial-connections-inactive-accounts#November 2026 Financial Connections inactive accounts]] — Inactive account notifications, readback and relink guidance.

- [[source-stripe-financial-connections-relink-hosted#November 2026 Financial Connections hosted relink]] — Dashboard-hosted relink workflow with dates and scope.

## Data refresh

`balance_refresh`, `ownership_refresh` and `transaction_refresh` are nullable and describe the latest respective attempts. The nullable `subscriptions` records requested recurring refresh subscriptions and lists `transactions` as a supported subscription. `supported_payment_method_types` separately lists `link` and `us_bank_account` as types that can be created from an account (raw lines 52–56, 88–92 and 158–174).

- [[source-stripe-financial-connections-balances#November 2026 Financial Connections balance data]] — Balance permissions, refreshes and retrieval constraints.

## Related

- [[source-stripe-api-financial-connections-accounts]] — Account lifecycle and events.
- [[source-stripe-api-financial-connections-accounts-disconnect]], [[source-stripe-api-financial-connections-accounts-refresh]] and [[source-stripe-api-financial-connections-accounts-subscribe]] — separate operations.
- [[stripe-ach-direct-debit#Verification]] and [[source-stripe-ach-accept-payment]] — distinct ACH linking and permission context.

## Raw Sources

- [[raw/stripe-financial-connections-tokenized-account-numbers-2026-12-29|December 29, 2026 · Manage bank accounts with Tokenized Account Numbers]]

- [[raw/stripe-financial-connections-tokenized-account-numbers-2026-11-07|November 2026 capture]]

- [[raw/stripe-changelog-endive-2026-09-30-pending-and-expired-status-added-to-financial-connections-account-numbers-2026-11-07|September 2026 Endive account number pending and expired states]]
- [[raw/stripe-changelog-dahlia-2026-06-24-financial-connections-upcoming-deactivations-2026-11-07|June 2026 Dahlia upcoming Financial Connections deactivations changelog]]
- [[raw/stripe-changelog-clover-2025-11-17-tokenized-account-numbers-2026-11-07|November 17, 2025 Clover tokenized account number lifecycle changelog]]
- [[raw/stripe-api-financial-connections-accounts-object-2026-11-07|Financial Connections Account object, captured 2026-11-07]]
