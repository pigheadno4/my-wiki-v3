---
title: "Stripe — Create a Financial Connections Session"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/financial_connections/sessions/create"
raw_files:
  - "stripe-changelog-acacia-2024-09-30-financial-connections-additional-filters-2026-11-07.md"
  - "stripe-api-financial-connections-sessions-create-2026-11-07.md"
tags: [stripe, api-v1, financial-connections, sessions, permissions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents server-side `POST /v1/financial_connections/sessions`. Pass the returned Session's `client_secret` to Stripe.js to launch the Financial Connections authorization flow (raw lines 5–7, 18–27 and 97–99).

## Permissions and client return

The required `permissions` array lists the access features to request. The documented values are `balances`, `ownership`, `payment_method` and `transactions`. The optional `prefetch` array asks Stripe to retrieve balances, ownership or transaction data upon account creation. Requested permissions and prefetch do not establish a grant or completed data retrieval. The optional `return_url` applies to webviews and returns the user to the app after OAuth login in the native browser (raw lines 58–95).

The capture labels `account_holder`, `filters`, `limits` and `manual_entry` optional at the top level. Its linked parameter details are separate references (raw lines 70–80).

### September 2024 Acacia standalone Session subcategory filters

In `2024-09-30.acacia`, the REST change table adds `account_subcategories` under `filters` on the standalone Financial Connections Session Create request and on the [[source-stripe-api-financial-connections-sessions-object#Configuration, requests and collected accounts|Session object's filters]]. The release adds `mortgage`, `line_of_credit` and `credit_card` alongside the previously supported `checking` and `savings`. It leaves filter combinations, empty selections and eligibility for payment use unspecified (Changelog raw lines 5–17 and 59–66).

The binding table lists additions for Python, Java, Node.js, Go and .NET, with no binding change for Ruby or PHP. The role of the filter here is account selection in a standalone Session. See [[source-stripe-ach-direct-debit#September 2024 Acacia Financial Connections payment-method filters|ACH Direct Debit]] for the separate payment-method collection path (Changelog raw lines 19–55 and 147–149).

## Example and related routes

The sample first creates a Customer. Its authenticated request uses `Stripe-Version: 2026-10-28.endive`, selects that Customer as the holder, requests `payment_method` and `balances`, and sends `filters[country]=US`. Its non-live response shows singular `filters.country` and an empty accounts list. The separate [[source-stripe-api-financial-connections-sessions-object|Session object example]] instead shows a `filters.countries` array. Keep the examples scoped to their captures. They do not establish a universal nested filter shape or a completed authorization (Create raw lines 9–56, Session object capture lines 25–30).

- [[stripe-ios-sdk#Financial Connections and Identity]] — native Session-based linking in the iOS SDK.
- [[stripe-ach-direct-debit#Verification]] and [[source-stripe-ach-accept-payment]] — separate ACH bank linking and permission context.
- [[source-stripe-api-financial-connections-accounts]] — the linked Account resource and data refresh operations.

## Related raw API references

- [[raw/stripe-api-financial-connections-sessions-2026-11-07|Financial Connections Sessions API family]]

## Raw Sources

- [[raw/stripe-changelog-acacia-2024-09-30-financial-connections-additional-filters-2026-11-07|Standalone Financial Connections Session subcategory filters, API 2024-09-30.acacia]]
- [[raw/stripe-api-financial-connections-sessions-create-2026-11-07|Create a Session, captured 2026-11-07]]
