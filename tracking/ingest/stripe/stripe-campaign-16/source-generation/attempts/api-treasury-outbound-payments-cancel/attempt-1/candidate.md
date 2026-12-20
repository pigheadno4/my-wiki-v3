---
title: "November 2026 Cancel a Treasury OutboundPayment API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/outbound_payments/cancel"
raw_files:
  - "stripe-api-treasury-outbound-payments-cancel-2026-11-07.md"
tags: [stripe, treasury, outbound-payments, api-reference]
---

## Cancel an existing OutboundPayment

`POST /v1/treasury/outbound_payments/{id}/cancel` requires the OutboundPayment ID. It returns the OutboundPayment if cancellation succeeds and errors if the payment is already canceled or cannot be canceled. The capture gives no exact eligibility predicate or error code. (Raw lines 5–15 and 71–78.)

The non-live Endive example shows `status=canceled`, `cancelable=false`, a populated `status_transitions.canceled_at`, and an associated Transaction. These are response values after the illustrated call. The example gives no pre-call cancelability rule, timing guarantee, or ledger effect. (Raw lines 11–14, 19–25 and 53–69.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Outbound Payments|Treasury Outbound Payments]]
- [[source-stripe-api-treasury-outbound-payments|Outbound Payments API]]
- [[source-stripe-api-treasury-outbound-payments-object|OutboundPayment Object]]
- [[source-stripe-api-treasury-outbound-transfers-cancel|Cancel an OutboundTransfer]]

## Raw Sources

- [[raw/stripe-api-treasury-outbound-payments-cancel-2026-11-07|November 2026 Cancel a Treasury OutboundPayment API reference]]
