---
title: "November 2026 Stripe Money Management v2 Outbound Payment Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/money-management/outbound-payments/object"
raw_files:
  - "stripe-api-v2-money-management-outbound-payments-object-2026-11-07.md"
tags: [stripe, money-management, api-v2]
---

## Payment state and Transaction effects

A `v2.money_management.outbound_payment` identifies the requested amount and currency, source Financial Account and destination payout method. It starts in `processing`. A pending Transaction holds the funds while they remain part of the current balance, and `cancelable` indicates whether cancellation is available. When the payment becomes `posted`, the funds have left the account and the underlying Transaction posts. Cancellation before posting or failure to confirm returns funds by voiding the pending Transaction. For `returned`, the payment failed to arrive and a second posted Transaction on the same flow returns the funds (raw lines 54–69, 77–78, 98–114, 122–123).

- [[source-stripe-api-changelog#April 2025 Global Payouts preview launch]] — 2025-04-30.preview reference. Dated US and UK Global Payouts launch and Money Management v2 operation map.

- [[source-stripe-global-payouts-manage-payouts#November 2026 managing Stripe Global Payouts]] — Payout state, risk review, conditional reversal and reporting operations.

- [[source-stripe-global-payouts-testing#November 2026 Stripe Global Payouts testing]] — Sandbox funding and payout fixtures with distinct resource states and risk outcomes.

## Arrival, verification and status fields

The nullable `expected_arrival_date` describes expected arrival in the payout method. The attribute says the field is unset when **the payout method** is in a `failed`, `canceled` or `returned` state. That field description uses payout-method state language. See the separately documented [[source-stripe-api-v2-money-management-outbound-payments-cancel#Cancel a processing Outbound Payment|Cancel fixture]] for an Outbound Payment with top-level `status=canceled` and an expected arrival timestamp. Those two records describe different scopes (Object raw lines 74–75, Cancel raw lines 45–58).

Nullable `status_details` covers processing, failed or returned payments. Nullable `status_transitions` contains transition timestamps, and nullable `tracking_details` is information for tracking with the recipient bank. Nullable `recipient_verification` identifies the verification required where recipient-name verification is mandated. The schema also lists the nullable triggering `payout_intent` and gives `STRIPE` as the descriptor default when absent from account settings (raw lines 86–96, 116–126). The Object example shows a processing, cancelable payment and an expected arrival date. It leaves actual arrival unverified (raw lines 9–52).

- [[source-stripe-api-v2-money-management-outbound-payments-create#February 2026 preview Outbound Payment purpose]] — 2026-02-25.preview reference. Dated optional Outbound Payment purpose and distinct readback scope.

- [[source-stripe-api-changelog#June 2026 preview outbound internal review]] — 2026-06-24.preview reference. Dated Outbound Payment and Outbound Transfer internal review holds and failure reasons.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-money-management-v2#Outbound Payments]]
- [[source-stripe-api-v2-money-management-outbound-payments-create]]
- [[source-stripe-api-v2-money-management-outbound-payments-list]]
- [[source-stripe-api-treasury-outbound-payments-object]] for the separate Treasury v1 object.

- [[raw/stripe-api-v2-money-management-outbound-payments-2026-11-07]] — Outbound Payments API family and operation map.

- [[raw/stripe-api-v2-money-management-outbound-payments-event-types-2026-11-07]] — Outbound Payments event identifiers and trigger descriptions.

- [[raw/stripe-api-v2-money-management-outbound-payments-retrieve-2026-11-07]] — Outbound Payments Retrieve reference.

## Raw Sources

- [[raw/stripe-api-v2-money-management-outbound-payments-object-2026-11-07|Outbound Payment object API reference]]
