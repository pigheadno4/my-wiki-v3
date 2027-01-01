---
title: "November 2026 Stripe Money Management v2 Inbound Transfer Object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/money-management/inbound-transfers/object"
raw_files:
  - "stripe-api-v2-money-management-inbound-transfers-object-2026-12-29.md"
  - "stripe-api-v2-money-management-inbound-transfers-object-2026-11-07.md"
tags: [stripe, money-management, api-v2]
---

## December 29, 2026 · The Inbound Transfer object

Read the most recent `transfer_history` entry’s `type` to determine the current status of a Stripe v2 Inbound Transfer. The object now documents a nullable `metadata` map for structured key-value pairs.

- `amount` describes what will land in the Financial Account balance. `from` identifies the origin and `to` the destination. The US bank debit sequence is an example (lines 13–62, 74–75, 83–84, 92–96).
- Handle `metadata` separately from the freeform `description`. The example omits `metadata` (lines 9–64, 80–81, 89–90).

> [!warning] Contradiction
> The `created` description specifies UTC RFC 3339 millisecond precision, but the example’s top-level timestamp has six fractional digits (lines 17, 77–78).

On November 7, 2026, the attributes listed freeform `description` and went directly from `livemode` to `to`, with no separate `metadata` field (lines 80–90). On December 29, 2026, `description` remains unchanged and the reference adds nullable `metadata` for structured key-value pairs (lines 80–93). The latest history entry’s `type` still indicates current status (November 7, lines 92–93 and December 29, lines 95–96).

Evidence — [[raw/stripe-api-v2-money-management-inbound-transfers-object-2026-12-29|The Inbound Transfer object, December 29]] · Attributes, lines 74–96, especially `metadata` at lines 89–90 and `transfer_history` at lines 95–96.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Determine current status from history

For `v2.money_management.inbound_transfer`, `transfer_history` records changes in state. The most recent entry's `type` indicates the transfer's current status. The example shows canonical `bank_debit_queued`, `bank_debit_processing` and `bank_debit_succeeded` history entries with `created` and `effective_at` timestamps. The example supplies no exhaustive state list, failure handling or settlement timing guarantee (raw lines 37–64, 66–93).

- [[source-stripe-api-v2-money-management-inbound-transfers-list#September 2026 preview Inbound Transfer history and list date filters]] — September preview removes the history level field and separately changes date filters on named List operations.

- [[source-stripe-api-balance-transactions-object#April 2026 Dahlia inbound Transfer balance transaction types]] — 2026-04-22.dahlia reference. Dated inbound-transfer type mapping and separate lifecycle scope.

## Amount and accounts

`amount` gives the amount in the specified currency that will land in the Financial Account balance. Nested `from` describes the origin and `to` the destination. The example shows a US bank PaymentMethod, debited and credited amounts, the receiving Financial Account and a receipt URL. It uses a test-prefixed ID and omits the separately documented `livemode` boolean (raw lines 9–36, 74–93).

The field description specifies UTC RFC 3339 millisecond precision for the transfer's `created`, while the example's top-level timestamp shows six fractional digits (raw lines 17, 77–78).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-money-management-v2#Inbound Transfers]]
- [[source-stripe-api-v2-money-management-inbound-transfers]]
- [[source-stripe-api-v2-money-management-inbound-transfers-create]]
- [[stripe-treasury-money-movement#Inbound Transfers]]
- [[source-stripe-api-treasury-inbound-transfers-object]] for the v1 status fields.

- [[raw/stripe-api-v2-money-management-inbound-transfers-event-types-2026-11-07]] — Inbound Transfers event identifiers and trigger descriptions.

- [[raw/stripe-api-v2-money-management-inbound-transfers-retrieve-2026-11-07]] — Inbound Transfers Retrieve reference.

## Raw Sources

- [[raw/stripe-api-v2-money-management-inbound-transfers-object-2026-12-29|December 29, 2026 · The Inbound Transfer object]]

- [[raw/stripe-api-v2-money-management-inbound-transfers-object-2026-11-07|Inbound Transfer object API reference]]
