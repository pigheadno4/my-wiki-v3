---
title: "November 2026 Treasury TransactionEntry Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/transaction_entries/object"
raw_files:
  - "stripe-api-treasury-transaction-entries-object-2026-11-07.md"
tags: [stripe, treasury, transaction-entries, api-reference]
---

## Entry impact, timing, and associated flow

A `treasury.transaction_entry` reports its current impact on the FinancialAccount balance through `balance_impact`. `effective_at` identifies when it affects the account balance, while `created` is when the object was created, in Unix seconds. The object identifies the FinancialAccount, an expandable parent `transaction`, and a nullable `flow`. The nullable `flow_details` is omitted by default and can be requested with `expand`. (Raw lines 30–60 and 92–93.)

`flow_type` identifies the associated flow. The separate `type` identifies the specific movement that generated the entry. For OutboundPayments and OutboundTransfers, the documented types distinguish the base movement, cancellation, failure, posting, and return. That classification supplies no fixed sequence of entries. (Raw lines 59–87 and 95–156.)

The non-live example is associated with an outbound transfer and shows `outbound_pending=-1000` with no cash or inbound-pending impact. Those are fixture values and establish no live balance or settlement. (Raw lines 9–28.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-transactions#Transaction Entries|Treasury Transaction Entries]]
- [[source-stripe-api-treasury-transaction-entries-list|List TransactionEntries by FinancialAccount and Transaction]]
- [[source-stripe-api-treasury-transactions-object|Treasury Transaction Object]]
- [[stripe-financial-reporting|Stripe Financial Reporting API]]
- [[stripe-financial-account-disclosures|React Financial Account disclosures]]

- [[raw/stripe-api-treasury-transaction-entries-retrieve-2026-11-07]] — Transaction Entries Retrieve endpoint.

## Raw Sources

- [[raw/stripe-api-treasury-transaction-entries-object-2026-11-07|November 2026 Treasury TransactionEntry Object reference]]
