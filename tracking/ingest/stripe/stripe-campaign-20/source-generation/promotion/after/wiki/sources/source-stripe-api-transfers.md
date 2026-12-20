---
title: "November 2026 Connect Transfers API"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/transfers"
raw_files:
  - "stripe-changelog-2014-08-04-retrieve-balance-histories-transfer-fields-2026-11-07.md"
  - "stripe-api-transfers-2026-11-07.md"
tags: [stripe, connect, transfers, api-reference]
---

## Resource scope

A Connect `Transfer` is created when funds move between Stripe accounts. Before April 6, 2017, it also represented movement from a Stripe account to a card or bank account. The reference traces that historical use to the separate Payout object and endpoints. (Raw lines 36–40.)

- [[raw/stripe-changelog-2015-02-10-transfers-require-sufficient-balance-test-mode-2026-11-07]] — 2015-02-10 historical Stripe API note. Transfers now require a sufficient account balance in test mode to better simulate live mode.

- [[raw/stripe-changelog-2015-07-07-transfers-in-transit-provide-status-2026-11-07]] — 2015-07-07 historical Stripe API note. Transfers submitted to the bank that haven't arrived now provide an in_transit status.

- [[raw/stripe-changelog-2015-07-28-transfers-immediately-processed-trigger-balance-available-2026-11-07]] — 2015-07-28 historical Stripe API note. Transfers that are immediately processed now trigger the balance.available event.

- [[raw/stripe-changelog-2017-04-06-transfers-split-payouts-transfers-2026-11-07]] — 2017-04-06 historical Stripe API note. Transfers are now split into payouts and transfers.

## August 2014 transfer balance-history change

Stripe groups this change under August 4, 2014. The [[raw/stripe-changelog-2014-08-04-retrieve-balance-histories-transfer-fields-2026-11-07|archived change note captured November 7, 2026]] says `other_transfers`, `summary`, and `transactions` were removed from automatic Transfer responses in favor of `/v1/balance_transactions`, which centralizes the balance information those fields had returned. The same note dates removal across all API versions to June 20, 2024, including versions earlier than `2014-08-04` (raw lines 9–13). The historical REST upgrade example at line 21 uses `Stripe-Version: 2014-08-04`. The across-version removal governs availability of those fields.

See [[source-stripe-api-balance-transactions-object|Balance Transaction object]] for the current reference capture and [[source-stripe-api-changelog#2014|Stripe API Changelog for 2014]] for the release index.

## Operations and events

| Operation | Endpoint |
| --- | --- |
| Create | `POST /v1/transfers` |
| Update | `POST /v1/transfers/{id}` |
| Retrieve | `GET /v1/transfers/{id}`. See [[raw/stripe-api-transfers-retrieve-2026-11-07]] for the November Connect Transfer retrieval by ID. |
| List | `GET /v1/transfers`. See [[raw/stripe-api-transfers-list-2026-11-07]] for the November Connect Transfers List filters and group selector. |

The family describes `transfer.created` on creation, `transfer.reversed` for full or partial reversals, and `transfer.updated` on description or metadata update. These are event descriptions. Use the endpoint references for argument support. (Raw lines 7–34.)

- [[raw/stripe-changelog-2015-02-16-renames-transfer-canceled-event-transfer-reversed-2026-11-07]] — 2015-02-16 historical Stripe API note. Renames the transfer.canceled event type to transfer.reversed.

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

- [[raw/stripe-changelog-2014-08-04-2026-11-07]] — Separate same-date release index.

## Raw Sources

- [[raw/stripe-changelog-2014-08-04-retrieve-balance-histories-transfer-fields-2026-11-07|August 4, 2014 transfer balance-history change note, captured November 7, 2026]]
- [[raw/stripe-api-transfers-2026-11-07|November 2026 Connect Transfers API family reference]]
