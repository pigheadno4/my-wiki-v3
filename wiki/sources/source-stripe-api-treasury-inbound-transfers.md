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

> [!warning] Contradiction
> The List introduction describes transfers sent from the FinancialAccount (List raw line 7), while its required account filter selects associated transfers (List raw lines 83–84). The v1 family describes funds entering the account from an owned PaymentMethod (family raw line 39). The captures leave the introductory wording unresolved. The November List reference documents the required associated FinancialAccount and optional status filter. See [[raw/stripe-api-treasury-inbound-transfers-list-2026-11-07]].

## Treasury v1 routes

| Operation | Endpoint |
| --- | --- |
| Create | `POST /v1/treasury/inbound_transfers` |
| Retrieve | `GET /v1/treasury/inbound_transfers/{id}`. See [[raw/stripe-api-treasury-inbound-transfers-retrieve-2026-11-07]] for the November Inbound Transfer retrieval by ID. |
| List | `GET /v1/treasury/inbound_transfers` |
| Cancel | `POST /v1/treasury/inbound_transfers/{id}/cancel` |

The reference lists separate test-mode POST helpers at `/v1/test_helpers/treasury/inbound_transfers/{id}/fail`, `/return`, and `/succeed`, with the latter two suffixes under the same path. (Raw lines 7–35.)

- [[raw/stripe-api-treasury-inbound-transfers-test-mode-succeed-2026-11-07]] — Simulate a successful Inbound Transfer through the dedicated test-mode helper.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Inbound Transfers|Treasury Inbound Transfers]]
- [[source-stripe-api-treasury-financial-accounts-object|Treasury FinancialAccount Object]]
- [[source-stripe-api-treasury-inbound-transfers-create|Create an InboundTransfer]]
- [[source-stripe-api-treasury-inbound-transfers-object|InboundTransfer Object]]
- [[source-stripe-api-treasury-inbound-transfers-cancel|Cancel an InboundTransfer]]
- [[source-stripe-api-treasury-inbound-transfers-test-mode-fail|Test-mode InboundTransfer Fail]]
- [[source-stripe-api-treasury-inbound-transfers-test-mode-return|Test-mode InboundTransfer Return]]

- [[source-stripe-api-v2-money-management-inbound-transfers-object]] — Separate Money Management v2 route. Object state fields and Money Management v2 scope.

- [[source-stripe-api-v2-money-management-inbound-transfers-list]] — Separate Money Management v2 route. List filters and operation-specific v2 behavior.

- [[source-stripe-api-v2-money-management-inbound-transfers]] — The separate v2 Inbound Transfer family and operation map.

## Raw Sources

- [[raw/stripe-api-treasury-inbound-transfers-2026-11-07|November 2026 Treasury Inbound Transfers API family reference]]
