---
title: "November 2026 Treasury Debit Reversals API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/debit_reversals"
raw_files:
  - "stripe-api-treasury-debit-reversals-2026-11-07.md"
tags: [stripe, treasury, debit-reversals, api-reference]
---

## Legacy Debit Reversals

Treasury for platforms v1 supports reversing some ReceivedDebits, depending on the originating network and source flow. Reversing one creates a separate `DebitReversal`. The capture says many Treasury v2 features are unavailable for legacy DebitReversals. It supplies neither a direct v2 replacement nor a full eligibility matrix. (Raw lines 21–23.)

| Operation | Treasury v1 endpoint |
| --- | --- |
| Create | `POST /v1/treasury/debit_reversals` |
| Retrieve | `GET /v1/treasury/debit_reversals/{id}` |
| List | `GET /v1/treasury/debit_reversals` |

Use the linked operation references for request fields, lifecycle and error behavior. (Raw lines 7–19.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Credit and Debit Reversals|Treasury Credit and Debit Reversals]]
- [[source-stripe-api-treasury-debit-reversals-create|Create a Treasury DebitReversal]]
- [[source-stripe-api-treasury-debit-reversals-list|List Treasury DebitReversals]]
- [[source-stripe-api-treasury-debit-reversals-object|Treasury DebitReversal Object]]
- [[source-stripe-api-treasury-received-debits|Treasury Received Debits]]

## Raw Sources

- [[raw/stripe-api-treasury-debit-reversals-2026-11-07|November 2026 Treasury Debit Reversals API family reference]]
