---
title: "Pay with Stripe Balance"
type: concept
category: technology
tags: [stripe, connect, stripe-balance, subscriptions, billing, accounts-v2]
---

## Definition

Pay with Stripe Balance lets Connect platforms collect subscription payments directly from connected accounts' available Stripe balances instead of using external payment methods like cards.

**Restrictions**: subscriptions only (not other goods/services); Accounts V2 preview only; cannot use Dynamic Payment Methods — must explicitly specify.

**Eligibility.** The platform must control an active connected account that has accepted a `full` service agreement and receives payments functionality through Connect. Only payment processing earnings qualify. Top-ups do not. See [[source-stripe-balance-pay#December 29, 2026 · Pay with Stripe balance|December 29 guide]]. The [[source-stripe-connect-integrate-billing-connect#December 29, 2026 · Charge SaaS fees to your connected accounts|Accounts v2 SaaS integration]] additionally requires both `merchant` and `customer` configurations, active merchant `card_payments` capability and sufficient available balance for a full payment.

## Settlement

- Confirmation is immediate. Domestic payments become available in the platform balance through same-day settlement (T+0).
- Where supported, cross-border payments settle the next day (T+1). Australian and Singaporean platforms can collect only from connected accounts in their respective countries. See [[source-stripe-balance-pay#December 29, 2026 · Pay with Stripe balance|December 29 guide]].

## Coverage

- The [[source-stripe-balance-pay#December 29, 2026 · Pay with Stripe balance|December 29 guide]] lists 34 connected-account countries and 14 presentment currencies (USD, CAD, GBP, EUR, CHF, NOK, CZK, DKK, HUF, PLN, RON, SEK, AUD and SGD).
- The connected account must support the currency. To accept balance payments in multiple currencies, create a separate price in each accepted currency for every product. Stripe converts funds to the platform’s default currency. Platforms in Australia and Singapore are limited to domestic collection.
- Check the country table for each connected account. For example, Canada supports CAD and USD, the UK supports GBP and EUR, Australia supports AUD, and Singapore supports SGD.

## Failure Handling

**Failure cause**: `insufficient_funds` if available balance in specified currency is insufficient (other-currency funds don't help).

**Automatic retries.** Enable retries for recurring subscription invoices that fail because of insufficient available funds. See [[source-stripe-balance-pay#December 29, 2026 · Pay with Stripe balance|December 29 guide]].
1. Stripe retries at least 24 hours after the failed payment.
2. If needed, Stripe retries again the next Sunday after the first retry.

**Avoidance strategies**:
- Tailor payout schedules to billing cycles (avoid payouts just before billing)
- Set minimum balance via Balance Settings API or Dashboard

**Manual retry.** Set the connected account’s payout schedule to `manual`. Listen for incoming payments and check the available balance until it covers the fee. Set the unpaid invoice’s payment method to `stripe_balance` and retry it. Restore the normal payout schedule after payment succeeds. See [[source-stripe-balance-pay#December 29, 2026 · Pay with Stripe balance|December 29 guide]].

- [[source-stripe-balance-pay#November 2026 SaaS platform service fees with Balance Pay]] — SaaS service fees with Balance Pay, insufficient funds and the dated Customer Account preview example.

## Required Consent

Must obtain connected account approval before debiting. Recommended language: authorize platform to debit Stripe account balance for recurring subscription charges.

## Reporting

**Platform**: Charge + BalanceTransaction (`type: payment`, `reporting_category: charge`).

**Connected account**: The `2025-03-31.basil` changelog documents a negative `stripe_balance_payment_debit` BalanceTransaction for payment and a positive `stripe_balance_payment_debit_reversal` BalanceTransaction for a refund. See [[source-stripe-api-balance-transactions-object#March 2025 Basil Pay with Stripe Balance transaction types|March 2025 Basil Pay with Stripe Balance transaction types]].

## Sources

- [[source-stripe-balance-pay#November 2026 · payments/pay-with-balance]] — November 2026 Accounts V2 preview guide to Balance Pay subscription eligibility, country-specific currencies, settlement and reporting.

> [!warning] Contradiction
> The November guide listed 14 currencies and CAD and USD only for Canada. It limited Australian and Singaporean platforms to domestic collections but omitted both countries from its platform local-settlement list. See [[source-stripe-balance-pay#November 2026 · payments/pay-with-balance]].

- [[source-stripe-balance-pay]] — primary source: eligibility, settlement, currencies, failure handling, reporting

## December 2026 documentation

- [[source-stripe-balance-pay#December 29, 2026 · Pay with Stripe balance|Pay with Stripe balance]] — December 2026 Accounts V2 preview guide for Connect platforms collecting subscription fees from Stripe balances and handling first-invoice versus renewal failures.
