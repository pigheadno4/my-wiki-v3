---
title: "Stripe — Refresh Financial Connections Account data"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/financial_connections/accounts/refresh"
raw_files:
  - "stripe-api-financial-connections-accounts-refresh-2026-11-07.md"
tags: [stripe, api-v1, financial-connections, permissions, webhooks]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/financial_connections/accounts/{id}/refresh`. It requires the Financial Connections Account ID and a `features` array. Available refresh features are `balance`, `ownership` and `transactions`. The singular request value `balance` differs from the Account object's `balances` permission. A valid ID with sufficient permissions returns an Account. Otherwise the call raises an error, with no exact code in the capture (refresh raw lines 5–16 and 52–71, Account object capture lines 94–107).

## Response and refresh status

The `2026-10-28.endive` example asks to refresh balance data. Its non-live response shows `balance: null` and `balance_refresh.status: pending`. It also shows top-level `status: pending`. The separate [[source-stripe-api-financial-connections-accounts-object|Account object reference]] documents link statuses `active`, `disconnected` and `inactive`. The top-level example value is a fixture discrepancy and does not establish an extra link status or a transition (refresh raw lines 11–16 and 28–44, Account object capture lines 109–119).

The [[source-stripe-api-financial-connections-accounts#Account and refresh events|Accounts family]] describes the refresh event as pending reaching either `succeeded` or `failed`. Check the feature's refresh status before relying on updated data. The response example illustrates a pending request and does not give a completion time (Accounts overview capture lines 53–60).

- [[source-stripe-financial-connections-balances#November 2026 Financial Connections balance data]] — Balance permissions, refreshes and retrieval constraints.

- [[source-stripe-financial-connections-fundamentals#November 2026 Financial Connections integration fundamentals]] — Account linking, permissions and data refresh fundamentals.

## Related

- [[source-stripe-api-financial-connections-accounts-subscribe]] — periodic data refresh subscription.
- [[stripe-ach-direct-debit#Verification]] and [[source-stripe-ach-accept-payment#Key integration details from the 2026-05-02 guide]] — ACH linking, identifier and permission context.

## Raw Sources

- [[raw/stripe-api-financial-connections-accounts-refresh-2026-11-07|Refresh Account data, captured 2026-11-07]]
