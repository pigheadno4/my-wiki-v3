---
title: "Stripe — The Balance object"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/balance/balance_object"
raw_files:
  - "stripe-api-balance-balance-object-2026-11-07.md"
tags: [stripe, balances, payouts, connect, issuing, api-v1]
---

## Summary

Stripe's November 7, 2026 object reference defines the `balance` response. `available` covers funds available for transfers or payouts, and `pending` covers funds that are not yet available. The reference documents per-currency and per-payment-type balances through the entries and their `source_types` breakdowns (raw lines 42–46 and 60–61).

- [[source-stripe-api-payouts-create]] — Create a Payout with the available balance and permitted source type.

## Other balance fields

- `connect_reserved` contains funds held due to negative balances on connected accounts where `account.controller.requirement_collection` is `application`, including Custom accounts. It is nullable and has currency and source-type detail (raw lines 48–49).
- `instant_available` is nullable and tracks funds eligible for Instant Payouts. See [[source-stripe-payouts-instant#Funds Eligibility (`instant_available` balance)|the Instant Payouts eligibility guide]] for its detailed conditions (raw lines 51–52).
- `issuing` is the nullable balance for spending on Issued Cards (raw lines 54–55).
- `refund_and_dispute_prefunding` is nullable and covers funds for future refunds, disputes, or a negative balance (raw lines 63–64).

- [[raw/stripe-changelog-basil-2025-05-28-add-refund-and-dispute-prefunding-to-balances-2026-11-07]] — May Basil Balance response refund_and_dispute_prefunding addition.

The illustrative response is test-mode and includes `available`, `pending` and `connect_reserved`. See raw lines 9–38 for the sample and 40–64 for the attributes.

- [[source-stripe-api-reserve-hold-create]] — Separate Reserve Hold creation API. The `connect_reserved` field above describes the balance scope.

- [[source-stripe-api-reserve-plan-object]] — Reserve Plan lifecycle states, funds-release scope and distinct Plan object fields.

## Related Pages

- [[stripe]]
- [[stripe-payouts]]
- [[source-stripe-api-balance]] — Balance endpoint and event overview
- [[source-stripe-payouts-minimum-balance]] — minimum-balance configuration
- [[source-stripe-payouts-reconciliation]] — BalanceTransaction-based reconciliation
- [[stripe-balance-pay]] — separate payment method

## Related raw API references

- [[raw/stripe-api-balance-balance-retrieve-2026-11-07|Retrieve a Balance]]
- [[raw/stripe-api-balance-settings-2026-11-07|Balance Settings API]]

## Raw Sources

- [[raw/stripe-api-balance-balance-object-2026-11-07|Stripe Balance object reference, captured 2026-11-07]]
