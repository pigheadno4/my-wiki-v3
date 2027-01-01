---
title: "November 2026 Treasury Credit Reversals API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/credit_reversals"
raw_files:
  - "stripe-api-treasury-credit-reversals-2026-11-07.md"
tags: [stripe, treasury, credit-reversals, api-reference]
---

## Legacy Credit Reversals

Treasury for platforms v1 lets you reverse some ReceivedCredits, depending on the originating network and source flow. Reversing one creates a separate `CreditReversal` object. This overview leaves the eligibility matrix and timing to the individual references. It directs new integrations to [Treasury for platforms v2 Received Credits](https://docs.stripe.com/api/v2/money-management/received-credits.md?api-version=preview), using the preview parameter in the reference's link. The routes below are v1. (Raw lines 7–23.)

| Operation | Treasury v1 endpoint |
| --- | --- |
| Create | `POST /v1/treasury/credit_reversals` |
| Retrieve | `GET /v1/treasury/credit_reversals/{id}` |
| List | `GET /v1/treasury/credit_reversals` |

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Credit and Debit Reversals|Treasury Credit and Debit Reversals]]
- [[source-stripe-api-treasury-credit-reversals-object|Treasury CreditReversal Object]]
- [[source-stripe-api-treasury-received-credits|Treasury Received Credits]]
- [[source-stripe-api-treasury-debit-reversals|Treasury Debit Reversals]]

## Raw Sources

- [[raw/stripe-api-treasury-credit-reversals-2026-11-07|November 2026 Treasury Credit Reversals API family reference]]
