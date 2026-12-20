---
title: "November 2026 Treasury Received Credits API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/received_credits"
raw_files:
  - "stripe-api-treasury-received-credits-2026-11-07.md"
tags: [stripe, treasury, received-credits, api-reference]
---

## Credits initiated outside the FinancialAccount

A Treasury for platforms v1 ReceivedCredit represents funds sent to a FinancialAccount, for example via ACH or wire. The money movement is initiated outside the receiving FinancialAccount. The November reference labels this v1 resource legacy and directs new integrations to [v2 Received Credits](https://docs.stripe.com/api/v2/money-management/received-credits.md?api-version=preview), using the preview parameter in the linked reference. (Raw lines 21–23.)

| Operation | Treasury v1 endpoint |
| --- | --- |
| Retrieve | `GET /v1/treasury/received_credits/{id}` |
| List | `GET /v1/treasury/received_credits` |
| Create in test mode | `POST /v1/test_helpers/treasury/received_credits` |

The family lists Create only as a test-mode helper. Use the individual references for inputs, status and timing. (Raw lines 7–19.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Received Credits and Debits|Treasury Received Credits and Debits]]
- [[source-stripe-api-treasury-received-credits-object|Treasury ReceivedCredit Object]]
- [[source-stripe-api-treasury-received-credits-test-mode-create|Create a test-mode ReceivedCredit]]
- [[source-stripe-api-treasury-inbound-transfers|Treasury Inbound Transfers]]
- [[source-stripe-api-treasury-credit-reversals|Treasury Credit Reversals]]

- [[source-stripe-api-treasury-inbound-transfers-object]] — Separate Inbound Transfer object and lifecycle.

- [[source-stripe-api-v2-money-management-received-credits-object]] — Separate Money Management v2 route. Object state fields and Money Management v2 scope.

- [[source-stripe-api-v2-money-management-received-credits-list]] — Separate Money Management v2 route. List filters and operation-specific v2 behavior.

## Raw Sources

- [[raw/stripe-api-treasury-received-credits-2026-11-07|November 2026 Treasury Received Credits API family reference]]
