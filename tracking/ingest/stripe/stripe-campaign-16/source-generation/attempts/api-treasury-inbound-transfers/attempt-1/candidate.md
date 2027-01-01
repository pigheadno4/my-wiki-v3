---
title: "November 2026 Treasury Inbound Transfers API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/inbound_transfers"
raw_files:
  - "stripe-api-treasury-inbound-transfers-2026-11-07.md"
tags: [stripe, treasury, inbound-transfers, api-reference]
---

## Fund a FinancialAccount with an owned PaymentMethod

The Treasury for platforms v1 InboundTransfer adds funds to your FinancialAccount from a PaymentMethod you own, via ACH debit. The November family reference calls these transfers legacy and points new integrations to [v2 Inbound Transfers](https://docs.stripe.com/api/v2/money-management/inbound-transfers.md). It leaves operation prerequisites, statuses, and errors to the individual references. (Raw lines 37–41.)

## Treasury v1 routes

| Operation | Endpoint |
| --- | --- |
| Create | `POST /v1/treasury/inbound_transfers` |
| Retrieve | `GET /v1/treasury/inbound_transfers/{id}` |
| List | `GET /v1/treasury/inbound_transfers` |
| Cancel | `POST /v1/treasury/inbound_transfers/{id}/cancel` |

The reference lists separate test-mode POST helpers at `/v1/test_helpers/treasury/inbound_transfers/{id}/fail`, `/return`, and `/succeed`, with the latter two suffixes under the same path. (Raw lines 7–35.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Inbound Transfers|Treasury Inbound Transfers]]
- [[source-stripe-api-treasury-financial-accounts-object|Treasury FinancialAccount Object]]
- [[source-stripe-api-treasury-inbound-transfers-create|Create an InboundTransfer]]
- [[source-stripe-api-treasury-inbound-transfers-object|InboundTransfer Object]]
- [[source-stripe-api-treasury-inbound-transfers-cancel|Cancel an InboundTransfer]]
- [[source-stripe-api-treasury-inbound-transfers-test-mode-fail|Test-mode InboundTransfer Fail]]
- [[source-stripe-api-treasury-inbound-transfers-test-mode-return|Test-mode InboundTransfer Return]]

## Raw Sources

- [[raw/stripe-api-treasury-inbound-transfers-2026-11-07|November 2026 Treasury Inbound Transfers API family reference]]
