---
title: "November 2026 Treasury Transaction Entries API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/transaction_entries"
raw_files:
  - "stripe-api-treasury-transaction-entries-2026-11-07.md"
tags: [stripe, treasury, transaction-entries, api-reference]
---

## Transaction Entries and version scope

A Treasury TransactionEntry represents an individual unit of money movement within a single Treasury Transaction. The November family reference labels these entries legacy Treasury for platforms v1, says they lack many v2 features, and directs new integrations to [v2 Transaction Entries](https://docs.stripe.com/api/v2/money-management/transaction-entries.md). The capture gives no migration plan or v1 retirement date. (Raw lines 17–19.)

| Operation | Treasury v1 endpoint |
| --- | --- |
| Retrieve | `GET /v1/treasury/transaction_entries/{id}` |
| List | `GET /v1/treasury/transaction_entries` |

Use the individual references for parameters and result details. (Raw lines 7–15.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-transactions#Transaction Entries|Treasury Transaction Entries]]
- [[source-stripe-api-treasury-transaction-entries-object|Treasury TransactionEntry Object]]
- [[source-stripe-api-treasury-transaction-entries-list|List Treasury TransactionEntries]]
- [[source-stripe-api-treasury-transactions|Treasury Transactions API]]
- [[source-stripe-api-balance-transactions-object|Payments Balance Transaction Object]]

## Raw Sources

- [[raw/stripe-api-treasury-transaction-entries-2026-11-07|November 2026 Treasury Transaction Entries API family reference]]
