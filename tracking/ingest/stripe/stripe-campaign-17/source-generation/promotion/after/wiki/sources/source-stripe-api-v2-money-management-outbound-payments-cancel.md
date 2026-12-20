---
title: "November 2026 Cancel a Stripe Money Management v2 Outbound Payment"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/money-management/outbound-payments/cancel"
raw_files:
  - "stripe-api-v2-money-management-outbound-payments-cancel-2026-11-07.md"
tags: [stripe, money-management, api-v2]
---

## Cancel a processing Outbound Payment

`POST /v2/money_management/outbound_payments/{id}/cancel` can cancel only processing OutboundPayments. The Endive request supplies the ID in the path with bearer authentication and shows no body. The endpoint returns an Outbound Payment. The non-live fixture shows `status=canceled`, `cancelable=false` and `status_transitions.canceled_at`. This capture leaves further eligibility within processing, cancellation timing and the funds outcome unspecified (raw lines 5–15, 19–22, 45–64).

## Documented errors

The two 400 cases are distinct. `outbound_payment_already_canceled` applies to an already canceled payment, and `outbound_payment_not_cancelable` applies to a payment that is ineligible for cancellation. The other listed errors are generic 404 `not_found` and 409 `idempotency_error` when a retry changes request parameters (raw lines 66–73).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-money-management-v2#Outbound Payments]]
- [[source-stripe-api-v2-money-management-outbound-payments-object]]
- [[stripe-treasury-money-movement#Outbound Payments]]
- [[source-stripe-api-treasury-outbound-payments-cancel]] for the separate Treasury v1 operation.

## Raw Sources

- [[raw/stripe-api-v2-money-management-outbound-payments-cancel-2026-11-07|Cancel an Outbound Payment API reference]]
