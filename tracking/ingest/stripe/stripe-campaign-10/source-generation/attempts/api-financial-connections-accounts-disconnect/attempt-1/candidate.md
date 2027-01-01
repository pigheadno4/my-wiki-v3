---
title: "Stripe — Disconnect a Financial Connections Account"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/financial_connections/accounts/disconnect"
raw_files:
  - "stripe-api-financial-connections-accounts-disconnect-2026-11-07.md"
tags: [stripe, api-v1, financial-connections, bank-accounts, disconnect]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/financial_connections/accounts/{id}/disconnect`. It disables the caller’s access to the Financial Connections Account and associated data such as balances and transactions. The path requires that Account's identifier (raw lines 5–15 and 48–51).

## Result and scope

The reference says a valid ID returns an Account and an invalid identifier raises an error. It does not specify an error status or code. The request example sets `Stripe-Version: 2026-10-28.endive` with a secret-key placeholder (raw lines 11–15 and 48–55).

The non-live fixture shows `status: disconnected`, empty `permissions` and `subscriptions`, and null refresh fields. It still lists `us_bank_account` as a supported payment-method type. This example does not establish continued debit access, mandate changes, reconnection or deletion of data already retained elsewhere (raw lines 19–46).

## Related

- [[source-stripe-api-financial-connections-accounts#Account and refresh events]] — account lifecycle, including disconnection and the separate deactivation event.
- [[source-stripe-api-financial-connections-accounts-object]] — Account fields and states.
- [[stripe-ach-direct-debit#Verification]] — separate ACH account-linking and verification context.

## Related raw API references

- [[raw/stripe-api-financial-connections-accounts-unsubscribe-2026-11-07|Unsubscribe from data refreshes]]

## Raw Sources

- [[raw/stripe-api-financial-connections-accounts-disconnect-2026-11-07|Disconnect an Account, captured 2026-11-07]]
