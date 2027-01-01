---
title: "November 2026 Treasury Outbound Payments API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/outbound_payments"
raw_files:
  - "stripe-api-treasury-outbound-payments-2026-11-07.md"
tags: [stripe, treasury, outbound-payments, api-reference]
---

## Choose OutboundPayment by destination owner

A Treasury for platforms v1 OutboundPayment sends funds to another party's external bank account or FinancialAccount. For an account belonging to the same user, the reference points to OutboundTransfer. The November capture labels these OutboundPayments legacy and directs new integrations to [Treasury v2 Outbound Payments](https://docs.stripe.com/api/v2/money-management/outbound-payments.md). (Raw lines 41–47.)

## Treasury v1 routes

| Operation | Endpoint |
| --- | --- |
| Create | `POST /v1/treasury/outbound_payments` |
| Retrieve | `GET /v1/treasury/outbound_payments/{id}`. See [[raw/stripe-api-treasury-outbound-payments-retrieve-2026-11-07]] for the November Outbound Payment retrieval by ID. |
| List | `GET /v1/treasury/outbound_payments` |
| Cancel | `POST /v1/treasury/outbound_payments/{id}/cancel` |

The reference lists Fail, Post, Return and Update as separate POST helpers under `/v1/test_helpers/treasury/outbound_payments/{id}`. The Update route uses the path as written. Fail, Post and Return add their respective `/fail`, `/post`, and `/return` suffixes. Helpers are callable only on test-mode objects. (Raw lines 7–39 and 45.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Outbound Payments|Treasury Outbound Payments]]
- [[source-stripe-api-treasury-outbound-transfers|Treasury Outbound Transfers for same-user destinations]]
- [[source-stripe-api-treasury-outbound-payments-create|Create an OutboundPayment]]
- [[source-stripe-api-treasury-outbound-payments-object|OutboundPayment Object]]
- [[source-stripe-api-treasury-outbound-payments-cancel|Cancel an OutboundPayment]]
- [[stripe-treasury-money-movement#Test helpers|Treasury test helpers]]
- [[stripe-payouts|Stripe Payouts]]

- [[source-stripe-api-v2-money-management-outbound-payments-object]] — Separate Money Management v2 route. Object state fields and Money Management v2 scope.

- [[source-stripe-api-v2-money-management-outbound-payments-list]] — Separate Money Management v2 route. List filters and operation-specific v2 behavior.

## Raw Sources

- [[raw/stripe-api-treasury-outbound-payments-2026-11-07|November 2026 Treasury Outbound Payments family reference]]
