---
title: "November 2026 Test-Mode Post a Treasury OutboundTransfer API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/outbound_transfers/test_mode_post"
raw_files:
  - "stripe-api-treasury-outbound-transfers-test-mode-post-2026-11-07.md"
tags: [stripe, treasury, outbound-transfers, test-helpers, api-reference]
---

## Simulate posting in test mode

`POST /v1/test_helpers/treasury/outbound_transfers/{id}/post` requires the ID of a test-created OutboundTransfer already in `processing`. The helper returns the OutboundTransfer in `posted` if successful. Already posted or otherwise ineligible transfers produce an error. The reference gives no specific error code or event delivery contract. (Raw lines 5–15 and 71–78.)

The non-live Endive ACH example shows `status=posted`, `cancelable=false`, a populated `posted_at`, and null failure, cancellation, and return timestamps. The fixture illustrates test mode and gives no evidence of live arrival. (Raw lines 11–15, 19–26 and 42–69.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Test helpers|Treasury test helpers]]
- [[source-stripe-api-treasury-outbound-transfers|Outbound Transfers API]]
- [[source-stripe-api-treasury-outbound-transfers-object#OutboundTransfer lifecycle and destination arrival|OutboundTransfer lifecycle]]
- [[source-stripe-api-treasury-outbound-transfers-test-mode-return|Test-mode OutboundTransfer Return]]

## Raw Sources

- [[raw/stripe-api-treasury-outbound-transfers-test-mode-post-2026-11-07|November 2026 Test-Mode Post a Treasury OutboundTransfer API reference]]
