---
title: "Stripe — Balances API overview"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/balance"
raw_files:
  - "stripe-api-balance-2026-11-07.md"
tags: [stripe, balances, payouts, settlement, webhooks, api-v1]
---

## Summary

Stripe's November 7, 2026 Balance API overview lists `GET /v1/balance` for the current Stripe account balance. The top-level `available` and `pending` fields comprise the payments balance (raw lines 7–20).

## Balance events and payout timing

The overview describes `balance.available` when the Stripe balance is updated, for example when charge funds become available for payout. It explicitly excludes negative transactions from this event. The page describes daily automatic bank transfers as the default. For the payout schedule and settlement rules that apply to a particular account, see [[stripe-payouts]] (raw lines 13–16).

## Related Pages

- [[stripe]]
- [[stripe-payouts]]
- [Balances and settlement time](https://docs.stripe.com/payments/balances.md)
- [Understanding Connect account balances](https://docs.stripe.com/connect/account-balances.md)

- [[source-stripe-api-reserves#Dashboard and API scope]] — Reserves API overview across Holds, Plans and Releases.

- [[source-stripe-api-reserve-hold-object]] — Reserve Hold object and field reference.

- [[source-stripe-api-reserve-plan-object]] — Reserve Plan object and field reference.

- [[source-stripe-api-reserve-release-object]] — Reserve Release object and field reference.

- [[source-stripe-api-stripe-balance-debit-agreements]] — Separate Stripe Balance Debit Agreements API for permission to debit another Stripe account’s balance.

- [[source-stripe-api-topups-cancel]] — Balance Top-up cancellation and the pending-only state requirement.

- [[source-stripe-api-topups-create]] — November Balance Top-up Create API and its payment-source boundary.

- [[source-stripe-api-topups-object]] — Balance funding Top-ups and their status.

## Related raw API references

- [[raw/stripe-api-balance-balance-object-2026-11-07|Balance object schema]]
- [[raw/stripe-api-balance-balance-retrieve-2026-11-07|Retrieve balance API operation]]

## Raw Sources

- [[raw/stripe-api-balance-2026-11-07|Balances API overview, captured 2026-11-07]]
