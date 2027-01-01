---
title: "Stripe — List Financial Connections Accounts"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/financial_connections/accounts/list"
raw_files:
  - "stripe-api-financial-connections-accounts-list-2026-11-07.md"
tags: [stripe, api-v1, financial-connections, pagination, bank-accounts]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] capture documents `GET /v1/financial_connections/accounts`. It returns Financial Connections Account objects. The filters can narrow results to the holder of the external accounts or the session that collected them (raw lines 5–16 and 56–75).

## Choose one holder or session filter

Pass at most one of `account_holder[account]`, `account_holder[customer]` or `session`. The first two select by the holder's Stripe Account or Customer respectively. `session` selects accounts collected as part of the specified Financial Connections Session. Stripe documents an error when more than one is passed, without naming an error code. The capture does not specify unfiltered visibility or authorization (raw lines 56–75).

## Pagination and example

The object-ID cursors are `ending_before` and `starting_after`. `limit` ranges from 1 to 100 with a default of 10. The response contains separate Account objects in `data` and returns an empty array when no more are available (raw lines 61–75).

The request example uses a secret-key placeholder, `Stripe-Version: 2026-10-28.endive` and `limit=3`. Its non-live response includes an active linked account held by a Customer. The fixture does not establish access to its balances, ownership or transactions (raw lines 11–54).

## Related

- [[source-stripe-api-financial-connections-accounts]] — family endpoints and events.
- [[source-stripe-api-financial-connections-accounts-object]] — Account field definitions.
- [[stripe-ach-direct-debit#Verification]] and [[source-stripe-ach-accept-payment]] — separate ACH bank linking and Financial Connections account identification.

## Raw Sources

- [[raw/stripe-api-financial-connections-accounts-list-2026-11-07|List Accounts, captured 2026-11-07]]
