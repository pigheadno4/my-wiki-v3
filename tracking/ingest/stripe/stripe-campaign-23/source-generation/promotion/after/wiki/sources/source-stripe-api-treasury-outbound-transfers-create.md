---
title: "November 2026 Create a Treasury OutboundTransfer API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/outbound_transfers/create"
raw_files:
  - "stripe-api-treasury-outbound-transfers-create-2026-11-07.md"
tags: [stripe, treasury, outbound-transfers, api-reference]
---

## Create and fund an OutboundTransfer

`POST /v1/treasury/outbound_transfers` requires the funding `financial_account`, an amount in cents, and a supported lowercase ISO currency code. The parameter table marks both `destination_payment_method` and `destination_payment_method_data` optional and says they are mutually exclusive. The capture gives no rule for omitting both. Separate PaymentMethod options, description, and metadata are optional. (Raw lines 76–100.)

The receiving-side `statement_descriptor` defaults to `transfer`. Supported characters are alphanumerics, spaces and `-#.$&*`. Maximum length is 10 characters for ACH and 140 for US domestic wire. Successful creation returns an OutboundTransfer initially in `processing`. The capture gives no specific error codes. (Raw lines 102–107.)

The Endive request supplies a destination PaymentMethod ID. The non-live ACH response shows `processing`, `cancelable=true`, and no posting or return timestamp. These values illustrate the fixture, with no evidence of eligibility or settlement. (Raw lines 11–20 and 24–74.)

- [[source-stripe-api-treasury-financial-accounts#January 2025 Acacia multiple Treasury Financial Accounts]] — 2025-01-27.acacia reference. Multiple Treasury v1 Financial Accounts, closure and linked-transfer field additions.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Outbound Transfers|Treasury Outbound Transfers]]
- [[source-stripe-api-treasury-outbound-transfers|Outbound Transfers API]]
- [[source-stripe-api-treasury-outbound-transfers-object|OutboundTransfer Object]]
- [[source-stripe-api-treasury-outbound-payments-create|Create an OutboundPayment for another party]]
- [[source-stripe-account-approvals#Rule and reviewer scope|Two-party approvals for agent-tagged API keys]]

## Raw Sources

- [[raw/stripe-api-treasury-outbound-transfers-create-2026-11-07|November 2026 Create a Treasury OutboundTransfer API reference]]
