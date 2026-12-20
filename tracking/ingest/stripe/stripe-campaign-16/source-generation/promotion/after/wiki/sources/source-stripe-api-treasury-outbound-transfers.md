---
title: "November 2026 Treasury Outbound Transfers API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/outbound_transfers"
raw_files:
  - "stripe-api-treasury-outbound-transfers-2026-11-07.md"
tags: [stripe, treasury, outbound-transfers, api-reference]
---

## Choose OutboundTransfer for the same entity

A Treasury for platforms v1 OutboundTransfer moves funds from a FinancialAccount to a PaymentMethod belonging to the same entity. The reference describes ACH or domestic wire to the user's own external bank account and points different-party destinations to OutboundPayments. It classifies the v1 resource as legacy and directs new integrations to [Treasury v2 Outbound Transfers](https://docs.stripe.com/api/v2/money-management/outbound-transfers.md?api-version=preview), using the preview parameter in the linked reference. (Raw lines 41–47.)

## Treasury v1 routes

| Operation | Endpoint |
| --- | --- |
| Create | `POST /v1/treasury/outbound_transfers` |
| Retrieve | `GET /v1/treasury/outbound_transfers/{id}`. See [[raw/stripe-api-treasury-outbound-transfers-retrieve-2026-11-07]] for the November Outbound Transfer retrieval by ID. |
| List | `GET /v1/treasury/outbound_transfers` |
| Cancel | `POST /v1/treasury/outbound_transfers/{id}/cancel` |

The separate POST helpers for Fail, Post, Return and Update can operate only on test-mode objects. They use `/v1/test_helpers/treasury/outbound_transfers/{id}`; Fail, Post and Return add the respective suffix. Use the operation references for inputs and preconditions. (Raw lines 7–39 and 45.)

- [[source-stripe-api-treasury-outbound-transfers-test-mode-return#Simulate return in test mode]] — Simulate a return through the documented test-mode helper.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Outbound Transfers|Treasury Outbound Transfers]]
- [[source-stripe-api-treasury-outbound-transfers-create|Create an OutboundTransfer]]
- [[source-stripe-api-treasury-outbound-transfers-object|OutboundTransfer Object]]
- [[source-stripe-api-treasury-outbound-transfers-cancel|Cancel an OutboundTransfer]]
- [[source-stripe-api-treasury-outbound-payments|Treasury Outbound Payments for another party]]
- [[stripe-treasury-money-movement#Test helpers|Treasury test helpers]]
- [[stripe-connect-transfers|Connect Transfers]]

## Raw Sources

- [[raw/stripe-api-treasury-outbound-transfers-2026-11-07|November 2026 Treasury Outbound Transfers family reference]]
