---
title: "November 2026 List Treasury TransactionEntries API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/transaction_entries/list"
raw_files:
  - "stripe-api-treasury-transaction-entries-list-2026-11-07.md"
tags: [stripe, treasury, transaction-entries, api-reference]
---

## List entries by FinancialAccount and Transaction

`GET /v1/treasury/transaction_entries` requires `financial_account`. Optional `transaction` restricts results to a parent Transaction, and optional `created` filters the entry creation interval. `order_by` sorts in reverse chronological order by `created` (default) or `effective_at`. The effective timestamp is a sorting option. The capture describes an interval filter only for creation time. (Raw lines 49–76.)

`starting_after` and `ending_before` page forward and backward. `limit` ranges from 1 to 100 and defaults to 10. The response puts up to `limit` TransactionEntries in `data` and returns an empty array at exhaustion. The non-live Endive example shows an outbound-transfer entry and its own sub-balance amounts, with no general sign or live outcome established. (Raw lines 11–47, 57–61 and 72–80.)

To read entries for a Transaction from a list context, use this endpoint and the optional parent `transaction` filter. The Transaction Object reference says embedded `entries` cannot be expanded on list endpoints. (Transaction Object [raw lines 57–58](../../raw/stripe-api-treasury-transactions-object-2026-11-07.md).)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-transactions#Transaction Entries|Treasury Transaction Entries]]
- [[source-stripe-api-treasury-transaction-entries|Treasury Transaction Entries API]]
- [[source-stripe-api-treasury-transaction-entries-object|Treasury TransactionEntry Object]]
- [[source-stripe-api-treasury-transactions-object|Treasury Transaction Object]]

## Raw Sources

- [[raw/stripe-api-treasury-transaction-entries-list-2026-11-07|November 2026 List Treasury TransactionEntries API reference]]
