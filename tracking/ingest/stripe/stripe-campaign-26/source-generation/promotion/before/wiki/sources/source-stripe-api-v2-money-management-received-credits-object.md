---
title: "November 2026 Stripe Money Management v2 Received Credit Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/money-management/received-credits/object"
raw_files:
  - "stripe-api-v2-money-management-received-credits-object-2026-11-07.md"
tags: [stripe, money-management, api-v2]
---

## Credited amount and originating flow

A `v2.money_management.received_credit` identifies the receiving Financial Account. `amount` is the amount and currency credited to that account. `amount_received` is what Stripe received externally before any conversion or fees. The nullable `balance_transfer` details accompany an internal Stripe balance transfer and the nullable `bank_transfer` details accompany an external transfer such as ACH, wire or RTP (raw lines 43–73, 96–103).

- [[source-stripe-api-changelog#June 2025 Money Management v2 preview migration]] — 2025-06-30.preview reference. Preview Financial Account, ReceivedCredit and outbound error changes.

## Balance and availability by status

| Status | Documented effect |
| --- | --- |
| `pending` | Stripe is still processing the credit. |
| `failed` | Stripe rejected the credit and the existing balance did not change. |
| `returned` | The credit went back to the originator bank and the original amount was deducted from the balance. |
| `succeeded` | The balance reflects the received funds. With delayed availability, the funds might still be unavailable. |

Nullable `status_details` provides details about the status and nullable `status_transitions` gives transition timestamps. The fixture illustrates a succeeded ACH transfer with a success timestamp and omits `amount_received`. The capture leaves actual availability timing and a complete fee schedule unspecified (raw lines 9–41, 51–55, 75–94).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-money-management-v2#Received Credits]]
- [[source-stripe-api-v2-money-management-received-credits-list]]
- [[source-stripe-api-v2-money-management-financial-addresses-credit]]
- [[stripe-treasury-money-movement#Received Credits and Debits]]
- [[source-stripe-api-treasury-received-credits-object]] for the separate v1 object.

- [[raw/stripe-api-v2-money-management-received-credits-2026-11-07]] — Received Credits API family and operation map.

- [[raw/stripe-api-v2-money-management-received-credits-event-types-2026-11-07]] — Received Credits event identifiers and trigger descriptions.

- [[raw/stripe-api-v2-money-management-received-credits-retrieve-2026-11-07]] — Received Credits Retrieve reference.

## Raw Sources

- [[raw/stripe-api-v2-money-management-received-credits-object-2026-11-07|Received Credit object API reference]]
