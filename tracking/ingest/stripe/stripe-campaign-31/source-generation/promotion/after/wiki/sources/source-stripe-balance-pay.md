---
title: "Stripe: Pay with Stripe Balance"
type: source
date_ingested: 2026-05-01
original_format: webpage
raw_files:
  - "stripe-balance-pay-2025.md"
tags: [stripe, connect, stripe-balance, subscriptions, accounts-v2, billing]
---

## Summary

Connect platform feature (Accounts V2 preview) to collect subscription payments directly from connected accounts' Stripe balances. Subscriptions only; 12 currencies; 34+ countries.

## Key Details

**Eligibility**: active connected account, platform-controlled, `card_payments` capability, Accounts V2 preview, cannot use Dynamic Payment Methods.

**Settlement**: domestic T+0, cross-border T+1.

**Failures**: `insufficient_funds` if balance in specified currency is insufficient. Automatic retries: 1st at ≥24h, 2nd on next Sunday.

**Avoidance**: tailor payout schedules; set minimum balance via Balance Settings API.

**Required consent**: must get connected account approval before first debit.

**BalanceTransaction types**: platform gets `type: payment`; connected account gets `type: stripe_balance_payment_debit`.

- [[source-stripe-api-balance-transactions-object#March 2025 Basil Pay with Stripe Balance transaction types]] — Basil scope for the negative connected-account payment debit and positive refund reversal.

- [[source-stripe-api-stripe-balance-debit-agreements]] — Dated Stripe Balance Debit Agreement resource and Intent handoff.

- [[source-stripe-api-stripe-balance-debit-agreements-create]] — Create an agreement through its separately scoped API.

- [[source-stripe-api-stripe-balance-debit-agreements-object]] — Agreement fields and lifecycle scope.

- [[source-stripe-api-stripe-balance-debit-agreements-revoke]] — Revoke an agreement through the separately documented operation.

- [[source-stripe-api-payment-methods-object#March 2026 preview Stripe Balance PaymentMethod source type]] — 2026-03-25.preview reference. Dated Stripe Balance PaymentMethod source-type semantics and separate January precedent.

- [[source-stripe-connect-integrate-billing-connect#November 2026 Billing with Connect]] — Dated connected-account and platform billing flows.

## Raw Sources

- [[stripe-balance-pay-2025]] — verbatim webpage content (eligibility, currency table, failure handling, reporting)
