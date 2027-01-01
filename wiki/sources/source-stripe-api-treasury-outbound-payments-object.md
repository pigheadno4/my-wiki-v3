---
title: "November 2026 Treasury OutboundPayment Object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/outbound_payments/object"
raw_files:
  - "stripe-changelog-acacia-2024-09-30-displays-chips-tracking-details-treasury-outbound-wires-2026-11-07.md"
  - "stripe-api-treasury-outbound-payments-object-2026-11-07.md"
tags: [stripe, treasury, outbound-payments, api-reference]
---

## OutboundPayment lifecycle and destination arrival

`processing` means the OutboundPayment has been created and is pending. A confirmed payment whose funds have left the funding account becomes `posted`. The reference also lists `failed` and `canceled`. A payment that fails to arrive at the destination becomes `returned`. Nullable `returned_details` is set only when status is `returned`. The `expected_arrival_date` is an estimate and `status_transitions` records transition times. (Raw lines 81–85 and 102–118.)

- [[source-stripe-api-treasury-inbound-transfers-object#September 2026 Endive Treasury ACH return codes]] — 2026-09-30.endive reference. Dated v1 Treasury ACH return-code fields across inbound and outbound object types.

## Funding, destination, and reconciliation

A `treasury.outbound_payment` identifies the FinancialAccount funds are pulled from and an expandable associated Transaction. The nullable `destination_payment_method` can be empty when created with `destination_payment_method_data`, and the response can include separate PaymentMethod details. The `cancelable` boolean indicates whether cancellation is possible. The nullable hosted regulatory receipt URL applies when the movement is considered regulated under Stripe's money transmission licenses. Nullable tracking details contain network-specific information if available. (Raw lines 46–58, 72–88 and 120–124.)

The non-live example is `processing`, with a Transaction reference and null posting and return timestamps. The fixture leaves actual delivery unverified. (Raw lines 9–44.)

### September 2024 CHIPS wire tracking and nullable IMAD

The `2024-09-30.acacia` Treasury v1 changelog adds `tracking_details.us_domestic_wire.chips` for US domestic wires sent through CHIPS. It documents the response field for OutboundPayment and [[source-stripe-api-treasury-outbound-transfers-object#Funding, destination, and reconciliation|OutboundTransfer]]. It separately changes each object's `tracking_details.us_domestic_wire.imad` from string to nullable string (Changelog raw lines 5–25 and 69–76).

The REST Changes table also adds `chips` to the nested US domestic wire inputs of both test-mode Update helpers: [[source-stripe-api-treasury-outbound-payments-test-mode-update#Set tracking details in test mode|OutboundPayment Update]] and [[source-stripe-api-treasury-outbound-transfers-test-mode-update#Set tracking details in test mode|OutboundTransfer Update]]. The Java, Node.js, Go and .NET binding tables cover the additions separately from the Upgrade section (Changelog raw lines 19–25, 27–65 and 80–153). This release documents tracking details for the named Treasury v1 fields and test helpers. It establishes no wire arrival or live update operation.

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

- [[raw/stripe-changelog-acacia-2024-09-30-displays-chips-tracking-details-treasury-outbound-wires-2026-11-07|Treasury v1 CHIPS outbound wire tracking, API 2024-09-30.acacia]]
- [[raw/stripe-api-treasury-outbound-payments-object-2026-11-07|November 2026 Treasury OutboundPayment Object reference]]
