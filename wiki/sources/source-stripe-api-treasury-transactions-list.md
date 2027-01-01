---
title: "November 2026 List Treasury Transactions API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/transactions/list"
raw_files:
  - "stripe-api-treasury-transactions-list-2026-11-07.md"
tags: [stripe, treasury, transactions, api-reference]
---

## List transactions by FinancialAccount

`GET /v1/treasury/transactions` requires `financial_account`. Optional `created` filters the creation interval. The `status` filter accepts `open`, `posted`, or `void`. An open Transaction affects sub-balances while the current balance waits for posting. Posted means funds entered or left the account and affected the current balance. A void Transaction never impacted the balance. (Raw lines 53–59 and 79–89.)

### Filter by posting time

`order_by` sorts newest first by `created` (default) or `posted_at`. Filtering via `status_transitions.posted_at` requires both `status=posted` and `order_by=posted_at`. The capture does not describe ordering of null posting times or give exact error responses. (Raw lines 67–74 and 91–92.)

Use `starting_after` or `ending_before` for cursor pagination, with a `limit` from 1 to 100 (default 10). The response holds up to `limit` Transactions in `data`, with an empty array at exhaustion. The non-live Endive example shows an open Treasury Transaction associated with an OutboundTransfer and a null posting timestamp. (Raw lines 11–51, 61–65, 76–77 and 94–96.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-transactions#Transactions|Treasury Transactions]]
- [[source-stripe-api-treasury-transactions|Treasury Transactions API]]
- [[source-stripe-api-treasury-transactions-object|Treasury Transaction Object]]
- [[source-stripe-api-treasury-transaction-entries-list|List entries associated with a Treasury Transaction]]
- [[stripe-financial-reporting|Stripe Financial Reporting API]]

## Raw Sources

- [[raw/stripe-api-treasury-transactions-list-2026-11-07|November 2026 List Treasury Transactions API reference]]
