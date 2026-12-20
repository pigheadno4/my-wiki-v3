---
title: "Stripe — Financial Connections Accounts API overview"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/financial_connections/accounts"
raw_files:
  - "stripe-api-financial-connections-accounts-2026-11-07.md"
tags: [stripe, api-v1, financial-connections, bank-accounts, webhooks]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] capture defines a Financial Connections Account as an account outside Stripe for which access has been granted to some degree. The granted scope depends on the relevant integration; the family page does not enumerate access permissions (raw line 71).

## Operations

The collection `/v1/financial_connections/accounts` serves List. Under `/{id}`, the family maps Retrieve and the `disconnect`, `refresh`, `subscribe` and `unsubscribe` actions (raw lines 7–31).

- [[source-stripe-api-financial-connections-accounts-list]] — list Accounts.
- [[source-stripe-api-financial-connections-accounts-disconnect]] — disconnect an Account.
- [[source-stripe-api-financial-connections-accounts-refresh]] and [[source-stripe-api-financial-connections-accounts-subscribe]] — request or subscribe to data refresh.
- [[source-stripe-api-financial-connections-accounts-object]] — Account fields and statuses.

## Account and refresh events

The `financial_connections.account.deactivated` and `.reactivated` events track `active → inactive` and `inactive → active` respectively. `.disconnected` marks disconnection. Expected deactivation-date changes, upcoming deactivation and upcoming account number expiry have separate events (raw lines 35–51 and 62–69).

The `.refreshed_balance`, `.refreshed_ownership` and `.refreshed_transactions` events occur when their respective refresh status moves from `pending` to either `succeeded` or `failed`. Check the relevant status before relying on updated data (raw lines 53–60). The family gives no refresh retry or timing contract. See [[source-stripe-api-events-types]] for the dated v1 snapshot catalog and [[stripe-ach-direct-debit#Verification|ACH verification]] for bank linking.

## Related raw API references

- [[raw/stripe-api-financial-connections-accounts-retrieve-2026-11-07|Retrieve an Account]]
- [[raw/stripe-api-financial-connections-accounts-unsubscribe-2026-11-07|Unsubscribe from data refreshes for an Account]]

## Raw Sources

- [[raw/stripe-api-financial-connections-accounts-2026-11-07|Financial Connections Accounts, captured 2026-11-07]]
