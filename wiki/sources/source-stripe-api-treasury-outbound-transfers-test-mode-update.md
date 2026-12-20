---
title: "November 2026 Test-Mode Update a Treasury OutboundTransfer API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/outbound_transfers/test_mode_update"
raw_files:
  - "stripe-api-treasury-outbound-transfers-test-mode-update-2026-11-07.md"
tags: [stripe, treasury, outbound-transfers, test-helpers, api-reference]
---

## Set tracking details in test mode

`POST /v1/test_helpers/treasury/outbound_transfers/{id}` sets network-specific tracking details on a test-created OutboundTransfer. The transfer must be noncancelable and outside the `canceled` and `failed` states. Both `id` and `tracking_details` are required. It returns the OutboundTransfer with updated details and errors for an invalid state or when tracking details were already set. The capture supplies no exact error code or exhaustive list of eligible states. (Raw lines 5–17 and 79–89.)

The Endive example sends an ACH tracking type and trace ID. The non-live response displays those details on a `posted` OutboundTransfer with `cancelable=false`. The fixture provides no evidence that setting details changes status or affects live arrival. (Raw lines 11–17, 21–26 and 58–77.)

- [[source-stripe-api-treasury-outbound-payments-object#September 2024 CHIPS wire tracking and nullable IMAD]] — 2024-09-30.acacia reference. Treasury v1 domestic CHIPS tracing and test-helper scope.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Test helpers|Treasury test helpers]]
- [[source-stripe-api-treasury-outbound-transfers|Outbound Transfers API]]
- [[source-stripe-api-treasury-outbound-transfers-object#Funding, destination, and reconciliation|OutboundTransfer tracking fields]]
- [[source-stripe-api-treasury-outbound-transfers-test-mode-post|Test-mode OutboundTransfer Post]]

## Raw Sources

- [[raw/stripe-api-treasury-outbound-transfers-test-mode-update-2026-11-07|November 2026 Test-Mode Update a Treasury OutboundTransfer API reference]]
