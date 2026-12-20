---
title: "November 2026 Stripe Money Management v2 Inbound Transfers"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/money-management/inbound-transfers"
raw_files:
  - "stripe-api-v2-money-management-inbound-transfers-2026-11-07.md"
tags: [stripe, money-management, api-v2]
---

## Same-user transfer direction

An InboundTransfer moves money from a user-owned PaymentMethod to a Financial Account belonging to the same user (raw line 21). Creation parameters, supported rails, eligibility, timing and errors are operation-specific details beyond this family overview.

## Inbound Transfer endpoint map

| Operation | API route |
| --- | --- |
| Create | `POST /v2/money_management/inbound_transfers` |
| Retrieve | `GET /v2/money_management/inbound_transfers/{id}` |
| List | `GET /v2/money_management/inbound_transfers` |

The family map lists these three operations (raw lines 7–19). Cancellation support and test helpers for v2 remain unspecified by this page. The Treasury v1 family separately documents its own operation set.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-money-management-v2#Inbound Transfers]]
- [[source-stripe-api-v2-money-management-inbound-transfers-create]]
- [[source-stripe-api-v2-money-management-inbound-transfers-list]]
- [[source-stripe-api-v2-money-management-inbound-transfers-object]]
- [[source-stripe-api-treasury-inbound-transfers]] for the Treasury v1 family.

- [[raw/stripe-api-v2-money-management-inbound-transfers-event-types-2026-11-07]] — Inbound Transfers event identifiers and trigger descriptions.

- [[raw/stripe-api-v2-money-management-inbound-transfers-retrieve-2026-11-07]] — Inbound Transfers Retrieve reference.

## Raw Sources

- [[raw/stripe-api-v2-money-management-inbound-transfers-2026-11-07|Inbound Transfers API family]]
