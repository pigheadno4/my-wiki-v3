---
title: "November 2026 Treasury Transactions API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/transactions"
raw_files:
  - "stripe-api-treasury-transactions-2026-11-07.md"
tags: [stripe, treasury, transactions, api-reference]
---

## FinancialAccount balance changes and version scope

A Treasury Transaction represents a change to a FinancialAccount balance. The November reference identifies this family as legacy Treasury for platforms v1 and says it lacks many v2 features. It directs new integrations to [Treasury v2 Transactions](https://docs.stripe.com/api/v2/money-management/transactions.md). The capture gives no v1 retirement date or migration contract. (Raw lines 17–19.)

| Operation | Treasury v1 endpoint |
| --- | --- |
| Retrieve | `GET /v1/treasury/transactions/{id}` |
| List | `GET /v1/treasury/transactions` |

Use the individual references for inputs, statuses and error behavior. (Raw lines 7–15.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-transactions#Transactions|Treasury Transactions]]
- [[source-stripe-api-treasury-transactions-object|Treasury Transaction Object]]
- [[source-stripe-api-treasury-transactions-list|List Treasury Transactions]]
- [[source-stripe-api-treasury-transaction-entries|Treasury Transaction Entries]]
- [[source-stripe-api-balance-transactions-object|Payments Balance Transaction Object]]

## Raw Sources

- [[raw/stripe-api-treasury-transactions-2026-11-07|November 2026 Treasury Transactions API family reference]]
