---
title: "November 2026 List Accounts v2 Accounts API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/accounts/list"
raw_files:
  - "stripe-api-v2-core-accounts-list-2026-11-07.md"
tags: [stripe, accounts-v2, connect, pagination, api-reference]
---

## Configuration and closure filters

`GET /v2/core/accounts` lists Accounts. The optional `applied_configurations` filter requires all supplied configurations to match. The allowed values are `customer`, `merchant`, and `recipient`. Omitting that filter places no restriction on configurations. The separate `closed` filter defaults to listing only Accounts that are not closed when omitted. (Raw lines 5–17 and 58–73.)

The Endive example requests `limit=2` and `applied_configurations[0]=customer`. It illustrates both a customer-only Account and an Account with customer, merchant and recipient configurations. The example does not establish ordering. (Raw lines 11–56.)

> [!warning] Contradiction
> The API v2 overview describes the multiple-configuration example as merchant or customer (`2025-12-15.clover`, overview raw lines 126–132). The List parameter description requires all supplied configurations (List raw lines 60–61). Its `2026-10-28.endive` fixture uses only customer (List raw lines 12–16). The two captures leave multiple-value behavior and the role of the API version unresolved. See [[source-stripe-api-v2-overview#Lists and response shaping]].

- [[raw/stripe-changelog-clover-2025-10-29-return-closed-v2-accounts-2026-11-07]] — 2025-10-29.preview reference. Dated Accounts v2 close and list behavior for closed accounts.

## Pagination and errors

Optional `limit` caps results and `page` accepts a page token. Results arrive in `data`, with nullable `next_page_url` and `previous_page_url` for navigation at the respective boundaries. The capture gives no default or range for `limit`. It lists two HTTP 400 access errors, 404 `not_found`, and 429 `account_rate_limit_exceeded`. The 429 description refers to update concurrency and specifies no separate GET rule. (Raw lines 75–101.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Accounts and configurations|Accounts v2 account operations]]
- [[source-stripe-api-v2-core-accounts-object|Accounts v2 Account Object]]
- [[source-stripe-api-v2-core-accounts-close|Close an Accounts v2 Account]]
- [[source-stripe-api-v2-overview#Lists and response shaping|API v2 lists and pagination]]
- [[source-stripe-accounts-v2-use-accounts-as-customers|Represent Customers with Accounts v2]]

## Raw Sources

- [[raw/stripe-api-v2-core-accounts-list-2026-11-07|November 2026 Accounts v2 List Accounts reference]]
