---
title: "November 2026 Cancel a Treasury InboundTransfer API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/inbound_transfers/cancel"
raw_files:
  - "stripe-api-treasury-inbound-transfers-cancel-2026-11-07.md"
tags: [stripe, treasury, inbound-transfers, api-reference]
---

## Cancel an existing InboundTransfer

`POST /v1/treasury/inbound_transfers/{id}/cancel` requires the InboundTransfer ID. Success returns the InboundTransfer. Stripe documents an error if the transfer has already been canceled or cannot be canceled. This reference gives no exhaustive list of eligible prior states or error codes. (Raw lines 5–15 and 74–81.)

The non-live Endive response illustrates `status=canceled`, `cancelable=false`, a populated `status_transitions.canceled_at`, null posting, failure, and return times, and a Transaction reference. The example gives no production timing or ledger-effect guarantee. (Raw lines 11–14, 19–36 and 61–72.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Inbound Transfers|Treasury Inbound Transfers]]
- [[source-stripe-api-treasury-inbound-transfers|Inbound Transfers API]]
- [[source-stripe-api-treasury-inbound-transfers-object|InboundTransfer Object and cancelable field]]
- [[source-stripe-api-treasury-inbound-transfers-test-mode-fail|Test-mode InboundTransfer Fail]]

## Raw Sources

- [[raw/stripe-api-treasury-inbound-transfers-cancel-2026-11-07|November 2026 Cancel a Treasury InboundTransfer API reference]]
