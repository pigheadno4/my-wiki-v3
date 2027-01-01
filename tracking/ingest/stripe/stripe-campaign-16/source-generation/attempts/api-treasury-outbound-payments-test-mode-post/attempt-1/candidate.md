---
title: "November 2026 Test-Mode Post a Treasury OutboundPayment API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/outbound_payments/test_mode_post"
raw_files:
  - "stripe-api-treasury-outbound-payments-test-mode-post-2026-11-07.md"
tags: [stripe, treasury, outbound-payments, test-helpers, api-reference]
---

## Simulate posting in test mode

`POST /v1/test_helpers/treasury/outbound_payments/{id}/post` requires the ID of an OutboundPayment created in test mode and already in `processing`. The helper transitions it to `posted` and returns that OutboundPayment. It errors if the payment was already posted or cannot be posted. The capture gives no further eligibility criteria or error codes. (Raw lines 5–15 and 56–63.)

The non-live Endive example shows `posted`, a populated `status_transitions.posted_at`, a Transaction, and null failure, return, and cancellation times. These are simulated state changes and do not establish live delivery. (Raw lines 11–15 and 41–54.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Test helpers|Treasury test helpers]]
- [[source-stripe-api-treasury-outbound-payments|Outbound Payments API]]
- [[source-stripe-api-treasury-outbound-payments-object#OutboundPayment lifecycle and destination arrival|OutboundPayment lifecycle]]
- [[source-stripe-api-treasury-outbound-payments-test-mode-return|Test-mode OutboundPayment Return]]

## Raw Sources

- [[raw/stripe-api-treasury-outbound-payments-test-mode-post-2026-11-07|November 2026 Test-Mode Post a Treasury OutboundPayment API reference]]
