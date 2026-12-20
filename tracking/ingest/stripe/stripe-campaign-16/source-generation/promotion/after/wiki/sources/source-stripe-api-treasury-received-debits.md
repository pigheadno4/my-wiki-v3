---
title: "November 2026 Treasury Received Debits API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/received_debits"
raw_files:
  - "stripe-api-treasury-received-debits-2026-11-07.md"
tags: [stripe, treasury, received-debits, api-reference]
---

## Debits initiated outside the FinancialAccount

A Treasury for platforms v1 ReceivedDebit represents funds pulled from a FinancialAccount by a movement initiated outside that account. The November reference calls the v1 resource legacy and directs new integrations to [v2 Received Debits](https://docs.stripe.com/api/v2/money-management/received-debits.md?api-version=preview) with the preview parameter in the linked reference. The v1 capture supplies no v2 operation contract or retirement date. (Raw lines 21–23.)

| Operation | Treasury v1 endpoint |
| --- | --- |
| Retrieve | `GET /v1/treasury/received_debits/{id}` |
| List | `GET /v1/treasury/received_debits` |
| Create in test mode | `POST /v1/test_helpers/treasury/received_debits` |

The family lists Create only in the test helper namespace. The individual references supply the operation contracts. (Raw lines 7–19.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Received Credits and Debits|Treasury Received Credits and Debits]]
- [[source-stripe-api-treasury-received-debits-object|Treasury ReceivedDebit Object]]
- [[source-stripe-api-treasury-received-debits-test-mode-create|Create a test-mode ReceivedDebit]]
- [[source-stripe-api-treasury-debit-reversals|Treasury Debit Reversals]]
- [[source-stripe-api-issuing-disputes-create|Issuing Dispute creation reference]]

- [[source-stripe-api-treasury-debit-reversals-create]] — Separate Debit Reversal creation and its eligibility scope.

- [[source-stripe-api-issuing-disputes-create#Inputs and example]] — Separate Issuing Dispute request and Treasury Received Debit mention.

## Raw Sources

- [[raw/stripe-api-treasury-received-debits-2026-11-07|November 2026 Treasury Received Debits API family reference]]
