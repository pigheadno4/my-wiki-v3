---
title: "Stripe — Subscribe to Financial Connections Account refreshes"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/financial_connections/accounts/subscribe"
raw_files:
  - "stripe-api-financial-connections-accounts-subscribe-2026-11-07.md"
tags: [stripe, api-v1, financial-connections, transactions, permissions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/financial_connections/accounts/{id}/subscribe` for periodic data refresh. On an active account, Stripe says the data is typically refreshed once a day (raw lines 5–16).

## Inputs and result

Supply the Financial Connections Account ID and the required `features` array. This subscribe reference lists `transactions`. A valid ID and sufficient permissions yield an Account. Otherwise the call raises an error. The capture does not specify a particular error code or exact permission check (raw lines 55–68).

The request fixture uses `Stripe-Version: 2026-10-28.endive` and `features[]=transactions`. The non-live example has an active Account whose `subscriptions` contains `transactions` while `transaction_refresh.status` is `pending`. The subscription enables periodic refresh requests and the pending example does not demonstrate new transaction data (raw lines 11–16 and 35–53).

## Related

- [[source-stripe-api-financial-connections-accounts]] — separate account and refresh events.
- [[source-stripe-api-financial-connections-accounts-refresh]] — one-time data refresh for specified features.
- [[source-stripe-api-financial-connections-accounts-object]] — link status, grants and refresh state.
- [[stripe-ach-direct-debit#Verification]] — separate ACH account verification context.

## Related raw API references

- [[raw/stripe-api-financial-connections-accounts-unsubscribe-2026-11-07|Unsubscribe from periodic data refreshes]]

## Raw Sources

- [[raw/stripe-api-financial-connections-accounts-subscribe-2026-11-07|Subscribe to data refreshes for an Account, captured 2026-11-07]]
