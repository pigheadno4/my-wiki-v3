---
title: "November 2026 Create a Treasury InboundTransfer API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/inbound_transfers/create"
raw_files:
  - "stripe-api-treasury-inbound-transfers-create-2026-11-07.md"
tags: [stripe, treasury, inbound-transfers, api-reference]
---

## Create and initially process an InboundTransfer

`POST /v1/treasury/inbound_transfers` requires a destination `financial_account`, an `origin_payment_method` to debit, an amount in cents, and a supported lowercase ISO currency code. Optional description and metadata are available. An optional `statement_descriptor` is at most ten characters and can contain alphanumerics, spaces, and `-#.$&*`. When creation succeeds, the returned InboundTransfer initially has `status=processing`. The reference supplies no origin eligibility matrix or creation errors. (Raw lines 84–111.)

The Endive request uses a US bank account PaymentMethod created in the prerequisite. The non-live response shows `processing` and null failure and success timestamps. The prerequisite uses an individual holder type, while the response shows a company holder type in its bank details. The fixture does not establish how the holder type changes or which holder types are eligible. (Raw lines 9–27, 40–48 and 62–82.)

- [[source-stripe-api-treasury-inbound-transfers-object#November 2024 Acacia InboundTransfer origin payment method]] — 2024-11-20.acacia reference. Nullable Treasury v1 response origin_payment_method with separate ACH requirement.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Inbound Transfers|Treasury Inbound Transfers]]
- [[source-stripe-api-treasury-inbound-transfers|Inbound Transfers API]]
- [[source-stripe-api-treasury-inbound-transfers-object|InboundTransfer Object]]
- [[source-stripe-api-treasury-inbound-transfers-cancel|Cancel an InboundTransfer]]
- [[source-stripe-radar-rules-reference|Separately scoped Radar risk controls]]

- [[source-stripe-radar-rules-supported-attributes]] — Separate dated Radar attribute and risk-rule scope for Treasury.

## Raw Sources

- [[raw/stripe-api-treasury-inbound-transfers-create-2026-11-07|November 2026 Create a Treasury InboundTransfer API reference]]
