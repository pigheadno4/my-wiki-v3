---
title: "Stripe — Financial Connections Session object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/financial_connections/sessions/object"
raw_files:
  - "stripe-api-financial-connections-sessions-object-2026-11-07.md"
tags: [stripe, api-v1, financial-connections, sessions, permissions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes `financial_connections.session`. The nullable `account_holder` identifies the holder, and `accounts` lists accounts collected during the Session. The nullable `bank_account_token` holds account information if the user entered details manually. The nullable `client_secret` goes to the client to launch authentication (raw lines 38–56).

- [[source-stripe-ach-direct-debit#September 2024 Acacia Financial Connections payment-method filters]] — 2024-09-30.acacia reference. Financial Connections subcategory filters for payment-method creation.

## Configuration, requests and collected accounts

The nullable `filters`, `limits` and `manual_entry` describe collection restrictions, Session limits and manual-entry settings. `permissions` records requests for balances, ownership, payment method creation or transactions. The separate nullable `prefetch` field records data requested upon account creation. Use the Account object to inspect its granted permissions (Session object raw lines 58–95, Account object capture lines 94–107).

`return_url` is nullable and applies only to a webview integration. After OAuth login in the native browser it returns the user to the app (raw lines 97–98).

- [[source-stripe-api-financial-connections-sessions-create#September 2024 Acacia standalone Session subcategory filters]] — 2024-09-30.acacia reference. Acacia standalone Financial Connections Session filter scope.

## Example and related routes

The non-live fixture shows a Customer holder, empty collected accounts and requests for balances and payment method creation. The fixture uses a `filters.countries` array. The separate [[source-stripe-api-financial-connections-sessions-create|Create Session reference]] illustrates `filters[country]` and a singular `filters.country` field in its Endive example. The two captures do not establish a universal nested filter shape (Session object raw lines 9–36, Create Session capture lines 19–26 and 46–50).

- [[source-stripe-api-financial-connections-accounts-object]] — linked Account data and permission grants.
- [[stripe-ios-sdk#Financial Connections and Identity]] — native client context.
- [[stripe-ach-direct-debit#Verification]] and [[source-stripe-ach-accept-payment]] — separate ACH linking workflow.

## Raw Sources

- [[raw/stripe-api-financial-connections-sessions-object-2026-11-07|Financial Connections Session object, captured 2026-11-07]]
