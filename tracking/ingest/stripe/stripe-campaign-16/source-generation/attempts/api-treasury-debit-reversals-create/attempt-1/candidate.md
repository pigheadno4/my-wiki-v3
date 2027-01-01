---
title: "November 2026 Create a Treasury DebitReversal API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/debit_reversals/create"
raw_files:
  - "stripe-api-treasury-debit-reversals-create-2026-11-07.md"
tags: [stripe, treasury, debit-reversals, api-reference]
---

## Create from a ReceivedDebit

`POST /v1/treasury/debit_reversals` requires the `received_debit` ID and returns a separate `DebitReversal` object. Optional metadata supports unsetting one key by posting an empty value or clearing all keys by posting empty `metadata`. The operation reference gives no eligibility matrix, deadlines, or specific error responses. (Raw lines 5–16 and 42–52.)

The Endive request uses a secret-key placeholder. Its non-live ACH response includes a FinancialAccount, original ReceivedDebit, and Transaction. It shows `processing` with null `status_transitions.completed_at`, so the example illustrates a created reversal whose completion is pending. Use the object reference for lifecycle semantics. (Raw lines 11–40.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Credit and Debit Reversals|Treasury Credit and Debit Reversals]]
- [[source-stripe-api-treasury-debit-reversals|Treasury Debit Reversals API]]
- [[source-stripe-api-treasury-debit-reversals-object|Treasury DebitReversal Object]]
- [[source-stripe-api-treasury-received-debits-object|Treasury ReceivedDebit Object]]

## Raw Sources

- [[raw/stripe-api-treasury-debit-reversals-create-2026-11-07|November 2026 Create a Treasury DebitReversal API reference]]
