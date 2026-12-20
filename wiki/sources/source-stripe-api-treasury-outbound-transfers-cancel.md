---
title: "November 2026 Cancel a Treasury OutboundTransfer API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/outbound_transfers/cancel"
raw_files:
  - "stripe-api-treasury-outbound-transfers-cancel-2026-11-07.md"
tags: [stripe, treasury, outbound-transfers, api-reference]
---

## Cancel before payout

`POST /v1/treasury/outbound_transfers/{id}/cancel` requires the OutboundTransfer ID. The reference says cancellation is possible if the funds have yet to be paid out. Success returns the OutboundTransfer. An already canceled or otherwise noncancelable object causes an error. The capture supplies no exact state predicate beyond the stated pre-payout boundary or specific error code. (Raw lines 5–15 and 71–78.)

The non-live Endive ACH example shows `status=canceled`, `cancelable=false`, a populated `canceled_at`, null `posted_at`, and an associated Transaction. The fixture supplies no independent evidence of any ledger effect or live timing. (Raw lines 11–14, 19–25 and 42–69.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Outbound Transfers|Treasury Outbound Transfers]]
- [[source-stripe-api-treasury-outbound-transfers|Outbound Transfers API]]
- [[source-stripe-api-treasury-outbound-transfers-object|OutboundTransfer Object]]
- [[source-stripe-api-treasury-outbound-payments-cancel|Cancel an OutboundPayment]]

## Raw Sources

- [[raw/stripe-api-treasury-outbound-transfers-cancel-2026-11-07|November 2026 Cancel a Treasury OutboundTransfer API reference]]
