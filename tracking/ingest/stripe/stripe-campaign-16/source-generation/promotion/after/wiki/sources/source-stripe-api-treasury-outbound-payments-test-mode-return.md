---
title: "November 2026 Test-Mode Return a Treasury OutboundPayment API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/outbound_payments/test_mode_return"
raw_files:
  - "stripe-api-treasury-outbound-payments-test-mode-return-2026-11-07.md"
tags: [stripe, treasury, outbound-payments, test-helpers, api-reference]
---

## Simulate return in test mode

`POST /v1/test_helpers/treasury/outbound_payments/{id}/return` requires a test-created OutboundPayment already in `processing`. Stripe describes a transition to `returned` and a response containing that OutboundPayment. The ID is required and `returned_details` is optional for setting a return code. An already returned or otherwise ineligible payment causes an error. The capture gives no specific error code. (Raw lines 5–15 and 59–69.)

The non-live Endive request sends no return code. Its response example shows `status=returned`, `returned_details.code=account_closed`, Transaction references, and populated `posted_at` and `returned_at` timestamps. The capture gives no guaranteed default code, additional accepted starting state, or live behavior from those fixture values. (Raw lines 11–15 and 41–57.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Test helpers|Treasury test helpers]]
- [[source-stripe-api-treasury-outbound-payments|Outbound Payments API]]
- [[source-stripe-api-treasury-outbound-payments-object#OutboundPayment lifecycle and destination arrival|OutboundPayment lifecycle]]
- [[source-stripe-api-treasury-outbound-payments-test-mode-post|Test-mode OutboundPayment Post]]

## Raw Sources

- [[raw/stripe-api-treasury-outbound-payments-test-mode-return-2026-11-07|November 2026 Test-Mode Return a Treasury OutboundPayment API reference]]
