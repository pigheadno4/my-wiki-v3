---
title: "November 2026 Treasury DebitReversal Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/debit_reversals/object"
raw_files:
  - "stripe-api-treasury-debit-reversals-object-2026-11-07.md"
tags: [stripe, treasury, debit-reversals, api-reference]
---

## Treasury v1 DebitReversal lifecycle

A `treasury.debit_reversal` identifies the original ReceivedDebit. It exposes a nullable FinancialAccount described as the account to reverse funds from, a nullable linked-flows object, and a nullable, expandable associated Transaction. The reference describes the amount in cents and lists ACH and card as reversal rails. (Raw lines 31–55, 63–70 and 84–88.)

| Object status | Meaning in the November reference |
| --- | --- |
| `processing` | Initial state. |
| `failed` | The network resolved against the user. |
| `succeeded` | The network resolved in the user's favor and creates a crediting Transaction. |

The non-live ACH object illustrates `processing` with null `status_transitions.completed_at` and a Transaction already present. That association alone supplies no evidence of a completed credit. (Raw lines 9–29 and 72–88.)

For request filters, use the [[source-stripe-api-treasury-debit-reversals-list#List filters|List Treasury DebitReversals API]]. The November List reference describes different values for the status filter and does not map them to the object states. (List [raw lines 76–86](../../raw/stripe-api-treasury-debit-reversals-list-2026-11-07.md).)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Credit and Debit Reversals|Treasury Credit and Debit Reversals]]
- [[source-stripe-api-treasury-debit-reversals|Treasury Debit Reversals API]]
- [[source-stripe-api-treasury-received-debits-object|Treasury ReceivedDebit Object]]
- [[stripe-treasury-transactions#Transactions|Treasury Transactions]]

- [[raw/stripe-api-treasury-debit-reversals-retrieve-2026-11-07]] — Debit Reversals Retrieve endpoint.

- [[source-stripe-api-treasury-transactions-object]] — Treasury Transaction and its separate balance lifecycle.

## Raw Sources

- [[raw/stripe-api-treasury-debit-reversals-object-2026-11-07|November 2026 Treasury DebitReversal Object reference]]
