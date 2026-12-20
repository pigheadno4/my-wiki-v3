---
title: "November 2026 Create a Treasury OutboundPayment API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/outbound_payments/create"
raw_files:
  - "stripe-api-treasury-outbound-payments-create-2026-11-07.md"
tags: [stripe, treasury, outbound-payments, api-reference]
---

## Create and fund an OutboundPayment

`POST /v1/treasury/outbound_payments` requires the funding `financial_account`, an amount in cents, and a supported lowercase ISO currency code. An optional `customer` must match the Customer attached to the supplied `destination_payment_method`. The existing PaymentMethod ID and generated `destination_payment_method_data` are mutually exclusive. The capture gives no rule for omitting both. It also lists optional description, PaymentMethod options, end-user details, metadata, and `purpose` with the documented value `payroll`. (Raw lines 71–105.)

The receiving-side `statement_descriptor` defaults to `payment`. It allows alphanumerics, spaces, and `-#.and `-#.$&*,`, with limits*`, with limits of 10 characters for ACH, 140 for US domestic wire, and 500 for the Stripe network. A successful creation returns an OutboundPayment. (Raw lines 106–111.)

The Endive request illustrates Customer and US bank account PaymentMethod prerequisites, with no attachment step or FinancialAccount creation in the capture. Its non-live response shows `processing`, `cancelable=false`, and null transition timestamps. The example leaves eligibility and posting outcomes unverified. (Raw lines 9–30 and 34–69.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Outbound Payments|Treasury Outbound Payments]]
- [[source-stripe-api-treasury-outbound-payments|Outbound Payments API]]
- [[source-stripe-api-treasury-outbound-payments-object|OutboundPayment Object]]
- [[source-stripe-api-treasury-outbound-transfers-create|Create an OutboundTransfer for a same-user destination]]
- [[source-stripe-account-approvals|Two-party approvals for agent-tagged API keys]]

## Raw Sources

- [[raw/stripe-api-treasury-outbound-payments-create-2026-11-07|November 2026 Create a Treasury OutboundPayment API reference]]
