---
title: "November 2026 Test-Mode Return a Treasury OutboundTransfer API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/outbound_transfers/test_mode_return"
raw_files:
  - "stripe-api-treasury-outbound-transfers-test-mode-return-2026-11-07.md"
tags: [stripe, treasury, outbound-transfers, test-helpers, api-reference]
---

## Simulate return in test mode

> [!warning] Contradiction
> The guide says the sandbox return helper starts from `posted` (L372–L374), while the concept’s test-mode Return reference requires `processing`. The prerequisite remains unresolved. See [[source-stripe-treasury-connect-legacy-v1-moving-money-out-of-outbound-transfers]] for the November 7, 2026 evidence.

`POST /v1/test_helpers/treasury/outbound_transfers/{id}/return` requires a test-created OutboundTransfer already in `processing`. Its ID is required and `returned_details` is optional. The helper returns the OutboundTransfer in `returned` and errors if it is already returned or otherwise cannot be returned. The capture supplies no exact error code or nested input contract. (Raw lines 5–15 and 74–84.)

The non-live Endive ACH example shows `cancelable=false`, `status=returned`, and `returned_details.code=declined`. Its return details include a separate Transaction ID from the top-level associated Transaction. The example includes both `posted_at` and `returned_at` with the same value. This fixture leaves the stated `processing` prerequisite intact and does not establish a live funds outcome or default return code. (Raw lines 11–15, 19–29 and 42–72.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Test helpers|Treasury test helpers]]
- [[source-stripe-api-treasury-outbound-transfers|Outbound Transfers API and v2 guidance]]
- [[source-stripe-api-treasury-outbound-transfers-object#OutboundTransfer lifecycle and destination arrival|OutboundTransfer lifecycle]]
- [[source-stripe-api-treasury-outbound-transfers-test-mode-post|Test-mode OutboundTransfer Post]]

## Raw Sources

- [[raw/stripe-api-treasury-outbound-transfers-test-mode-return-2026-11-07|November 2026 Test-Mode Return a Treasury OutboundTransfer API reference]]
