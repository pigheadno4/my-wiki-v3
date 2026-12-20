---
title: "November 2026 Treasury Transaction Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/transactions/object"
raw_files:
  - "stripe-api-treasury-transactions-object-2026-11-07.md"
tags: [stripe, treasury, transactions, api-reference]
---

## Transaction status and balance impact

A `treasury.transaction` gives the amount in cents, the FinancialAccount, and the change to each sub-balance in `balance_impact`. The nullable `flow` identifies the movement that created the Transaction, and `flow_type` describes that movement. `status_transitions` records timestamps. (Raw lines 34–55, 60–97 and 114–115.)

| Status | Documented balance effect |
| --- | --- |
| `open` | Initial status. Updates sub-balances while the current balance stays unchanged until posting. |
| `posted` | Funds successfully entered or left the account and affected the current balance. |
| `void` | The Transaction never impacted the balance. The reference gives cancellation of an OutboundPayment before funds left as an example. |

The non-live fixture is an open Transaction associated with an OutboundTransfer and shows null posting and void times. Its sub-balance values do not establish a general sign rule, live movement, or settlement. (Raw lines 9–32 and 102–115.)

## Entries and flow details

`entries` and `flow_details` are separate nullable fields omitted by default and requested with `expand`. The object explicitly excludes `entries` expansion on every list endpoint. The [[source-stripe-api-treasury-transaction-entries-list|TransactionEntries List]] provides the dedicated entries route. (Raw lines 57–67.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-transactions#Transactions|Treasury Transactions]]
- [[source-stripe-api-treasury-transactions-list|List Treasury Transactions]]
- [[source-stripe-api-treasury-transaction-entries-object|Treasury TransactionEntry Object]]
- [[source-stripe-api-balance-transactions-object|Payments Balance Transaction Object]]
- [[stripe-financial-reporting|Stripe Financial Reporting API]]

- [[raw/stripe-api-treasury-transactions-retrieve-2026-11-07]] — Transactions Retrieve endpoint.

- [[source-stripe-api-treasury-transaction-entries-list]] — List entries via the separate endpoint using a parent Transaction filter.

## Raw Sources

- [[raw/stripe-api-treasury-transactions-object-2026-11-07|November 2026 Treasury Transaction Object reference]]
