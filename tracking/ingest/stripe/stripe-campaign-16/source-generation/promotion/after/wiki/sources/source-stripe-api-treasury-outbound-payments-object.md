---
title: "November 2026 Treasury OutboundPayment Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/outbound_payments/object"
raw_files:
  - "stripe-api-treasury-outbound-payments-object-2026-11-07.md"
tags: [stripe, treasury, outbound-payments, api-reference]
---

## OutboundPayment lifecycle and destination arrival

`processing` means the OutboundPayment has been created and is pending. A confirmed payment whose funds have left the funding account becomes `posted`. The reference also lists `failed` and `canceled`. A payment that fails to arrive at the destination becomes `returned`. Nullable `returned_details` is set only when status is `returned`. The `expected_arrival_date` is an estimate and `status_transitions` records transition times. (Raw lines 81–85 and 102–118.)

## Funding, destination, and reconciliation

A `treasury.outbound_payment` identifies the FinancialAccount funds are pulled from and an expandable associated Transaction. The nullable `destination_payment_method` can be empty when created with `destination_payment_method_data`, and the response can include separate PaymentMethod details. The `cancelable` boolean indicates whether cancellation is possible. The nullable hosted regulatory receipt URL applies when the movement is considered regulated under Stripe's money transmission licenses. Nullable tracking details contain network-specific information if available. (Raw lines 46–58, 72–88 and 120–124.)

The non-live example is `processing`, with a Transaction reference and null posting and return timestamps. The fixture leaves actual delivery unverified. (Raw lines 9–44.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Outbound Payments|Treasury Outbound Payments]]
- [[source-stripe-api-treasury-outbound-payments-create|Create an OutboundPayment]]
- [[source-stripe-api-treasury-outbound-payments-cancel|Cancel an OutboundPayment]]
- [[source-stripe-api-treasury-outbound-payments-test-mode-return|Test-mode OutboundPayment Return]]
- [[stripe-treasury-transactions#Transactions|Treasury Transactions]]

- [[raw/stripe-api-treasury-outbound-payments-list-2026-11-07]] — Outbound Payments List endpoint.

- [[raw/stripe-api-treasury-outbound-payments-retrieve-2026-11-07]] — Outbound Payments Retrieve endpoint.

- [[raw/stripe-api-treasury-outbound-payments-test-mode-fail-2026-11-07]] — Test helper for Outbound Payments, fail operation.

- [[source-stripe-api-treasury-financial-account-features-object]] — Separate Treasury Financial Account Features object and detailed status fields.

## Raw Sources

- [[raw/stripe-api-treasury-outbound-payments-object-2026-11-07|November 2026 Treasury OutboundPayment Object reference]]
