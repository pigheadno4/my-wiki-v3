---
title: "November 2026 Connect Transfers API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/transfers"
raw_files:
  - "stripe-api-transfers-2026-11-07.md"
tags: [stripe, connect, transfers, api-reference]
---

## Resource scope

A Connect `Transfer` is created when funds move between Stripe accounts. Before April 6, 2017, it also represented movement from a Stripe account to a card or bank account. The reference traces that historical use to the separate Payout object and endpoints. (Raw lines 36–40.)

## Operations and events

| Operation | Endpoint |
| --- | --- |
| Create | `POST /v1/transfers` |
| Update | `POST /v1/transfers/{id}` |
| Retrieve | `GET /v1/transfers/{id}`. See [[raw/stripe-api-transfers-retrieve-2026-11-07]] for the November Connect Transfer retrieval by ID. |
| List | `GET /v1/transfers`. See [[raw/stripe-api-transfers-list-2026-11-07]] for the November Connect Transfers List filters and group selector. |

The family describes `transfer.created` on creation, `transfer.reversed` for full or partial reversals, and `transfer.updated` on description or metadata update. These are event descriptions. Use the endpoint references for argument support. (Raw lines 7–34.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-connect-transfers#Transfers|Connect Transfers]]
- [[source-stripe-api-transfers-object|Connect Transfer Object]]
- [[source-stripe-api-transfers-create|Create a Connect Transfer]]
- [[source-stripe-api-transfers-update|Update a Connect Transfer]]
- [[source-stripe-api-transfer-reversals|Connect Transfer Reversals]]
- [[stripe-refunds#Connect|Refunds for Connect charges]]
- [[stripe-payouts|Stripe Payouts]]
- [Stripe guide to separate charges and transfers](https://docs.stripe.com/connect/separate-charges-and-transfers)

## Raw Sources

- [[raw/stripe-api-transfers-2026-11-07|November 2026 Connect Transfers API family reference]]
