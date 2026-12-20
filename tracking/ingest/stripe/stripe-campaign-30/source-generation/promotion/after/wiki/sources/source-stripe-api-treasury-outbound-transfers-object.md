---
title: "November 2026 Treasury OutboundTransfer Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/outbound_transfers/object"
raw_files:
  - "stripe-api-treasury-outbound-transfers-object-2026-11-07.md"
tags: [stripe, treasury, outbound-transfers, api-reference]
---

## OutboundTransfer lifecycle and destination arrival

`processing` means the transfer has been created and is pending. A confirmed transfer whose funds have left the FinancialAccount becomes `posted`. The reference also lists `failed` and `canceled`. Failure to arrive at the destination changes the status to `returned`, the only state in which `returned_details` is set. `expected_arrival_date` is an estimate and `status_transitions` records transition timestamps. (Raw lines 90–94, 105–106 and 111–121.)

- [[source-stripe-api-treasury-inbound-transfers-object#September 2026 Endive Treasury ACH return codes]] — 2026-09-30.endive reference. Dated v1 Treasury ACH return-code fields across inbound and outbound object types.

## Funding, destination, and reconciliation

A `treasury.outbound_transfer` reports the amount in cents and whether it can currently be canceled. It identifies the funding FinancialAccount, exposes a nullable destination PaymentMethod ID with separate instrument details, and provides an expandable associated Transaction. Nullable tracking details report network-specific information if available. The nullable hosted regulatory receipt URL is provided when Stripe considers the movement regulated under its money transmission licenses. (Raw lines 61–73, 84–97 and 123–127.)

The non-live ACH example shows `processing`, `cancelable=true`, an estimated arrival timestamp, null transition timestamps, and a Transaction ID. It supplies no exact cancellation window, failure reason, or delivery confirmation. (Raw lines 9–59.)

- [[source-stripe-api-treasury-outbound-payments-object#September 2024 CHIPS wire tracking and nullable IMAD]] — 2024-09-30.acacia reference. Treasury v1 domestic CHIPS tracing and test-helper scope.

- [[source-stripe-api-treasury-financial-accounts#January 2025 Acacia multiple Treasury Financial Accounts]] — 2025-01-27.acacia reference. Multiple Treasury v1 Financial Accounts, closure and linked-transfer field additions.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Outbound Transfers|Treasury Outbound Transfers]]
- [[source-stripe-api-treasury-outbound-transfers-create|Create an OutboundTransfer]]
- [[source-stripe-api-treasury-outbound-transfers-cancel|Cancel an OutboundTransfer]]
- [[stripe-treasury-transactions#Transactions|Treasury Transactions]]
- [[source-stripe-account-approvals#Rule and reviewer scope|Two-party approvals for agent-tagged creation requests]]

- [[raw/stripe-api-treasury-outbound-transfers-list-2026-11-07]] — Outbound Transfers List endpoint.

- [[raw/stripe-api-treasury-outbound-transfers-retrieve-2026-11-07]] — Outbound Transfers Retrieve endpoint.

- [[raw/stripe-api-treasury-outbound-transfers-test-mode-fail-2026-11-07]] — Test helper for Outbound Transfers, fail operation.

- [[source-stripe-api-treasury-financial-account-features-object]] — Separate Treasury Financial Account Features object and detailed status fields.

## Raw Sources

- [[raw/stripe-api-treasury-outbound-transfers-object-2026-11-07|November 2026 Treasury OutboundTransfer Object reference]]
