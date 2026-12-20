---
title: "November 2026 Treasury CreditReversal Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/credit_reversals/object"
raw_files:
  - "stripe-api-treasury-credit-reversals-object-2026-11-07.md"
tags: [stripe, treasury, credit-reversals, api-reference]
---

## Treasury v1 CreditReversal lifecycle

A `treasury.credit_reversal` links the FinancialAccount from which funds are reversed and the original ReceivedCredit. The associated `transaction` is nullable and expandable. The reference describes `amount` in cents and lists `ach` and `stripe` as reversal rails. A hosted regulatory receipt URL is nullable and is provided for movement considered regulated under Stripe's money transmission licenses. (Raw lines 30–51, 59–66 and 80–84.)

| Status | Meaning in the November capture |
| --- | --- |
| `processing` | Initial status. A pending Transaction holds funds that remain part of the FinancialAccount's current balance. |
| `posted` | The reversal was sent to the network and the funds left the account with the Transaction posting. |
| `canceled` | Describes stopping before network submission with no funds leaving. The capture marks this state currently unsupported. |

The non-live ACH example shows `processing`, an associated Transaction, and null `status_transitions.posted_at`. It illustrates the initial state. (Raw lines 9–28 and 68–84.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Credit and Debit Reversals|Treasury Credit and Debit Reversals]]
- [[source-stripe-api-treasury-credit-reversals|Treasury Credit Reversals API]]
- [[source-stripe-api-treasury-received-credits-object|Treasury ReceivedCredit Object]]
- [[stripe-treasury-transactions#Transactions|Treasury Transactions]]

- [[raw/stripe-api-treasury-credit-reversals-create-2026-11-07]] — Credit Reversals Create endpoint.

- [[raw/stripe-api-treasury-credit-reversals-list-2026-11-07]] — List Credit Reversals in the scoped Treasury family and inspect the documented filters and status example.

- [[raw/stripe-api-treasury-credit-reversals-retrieve-2026-11-07]] — Credit Reversals Retrieve endpoint.

- [[source-stripe-api-treasury-transactions-object]] — Treasury Transaction and its separate balance lifecycle.

## Raw Sources

- [[raw/stripe-api-treasury-credit-reversals-object-2026-11-07|November 2026 Treasury CreditReversal Object reference]]
