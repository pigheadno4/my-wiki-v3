---
title: "November 2026 Test-Mode Update a Treasury OutboundPayment API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/outbound_payments/test_mode_update"
raw_files:
  - "stripe-api-treasury-outbound-payments-test-mode-update-2026-11-07.md"
tags: [stripe, treasury, outbound-payments, test-helpers, api-reference]
---

## Set tracking details in test mode

`POST /v1/test_helpers/treasury/outbound_payments/{id}` sets network-specific tracking details on a test-created OutboundPayment. The payment must be noncancelable and outside the `canceled` and `failed` states. Both `id` and `tracking_details` are required. It returns the payment with updated details and errors for an invalid state or if tracking details have already been set. The capture gives no specific error code or full tracking schema. (Raw lines 5–17 and 64–74.)

The Endive request sets ACH tracking type and a trace ID. The non-live response shows those tracking details on a `posted` OutboundPayment with `cancelable=false`. The example illustrates this update on a posted payment and establishes no status transition or live result. (Raw lines 11–17, 21–26 and 43–62.)

- [[source-stripe-api-treasury-outbound-payments-object#September 2024 CHIPS wire tracking and nullable IMAD]] — 2024-09-30.acacia reference. Treasury v1 domestic CHIPS tracing and test-helper scope.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Test helpers|Treasury test helpers]]
- [[source-stripe-api-treasury-outbound-payments|Outbound Payments API]]
- [[source-stripe-api-treasury-outbound-payments-object#Funding, destination, and reconciliation|OutboundPayment tracking fields]]
- [[source-stripe-api-treasury-outbound-payments-test-mode-post|Test-mode OutboundPayment Post]]

## Raw Sources

- [[raw/stripe-api-treasury-outbound-payments-test-mode-update-2026-11-07|November 2026 Test-Mode Update a Treasury OutboundPayment API reference]]
