---
title: "Stripe — Multi-Currency Settlement"
type: source
date_ingested: 2026-05-11
original_format: webpage
canonical_url: "https://docs.stripe.com/payouts/multi-currency-settlement"
raw_files:
  - "stripe-payouts-multi-currency-settlement-2026-11-07.md"
  - "stripe-payouts-multicurrency-2026.md"
tags: [stripe, payouts, multi-currency, settlement, fx, bank-account]
date_updated: 2026-12-21
---

## November 2026 · payouts/multi-currency-settlement

The November 7, 2026 guide described how Stripe accounts could accrue balances and receive payouts in up to 18 supported currencies. It covered account-level setup and directed Connect platforms offering settlement to connected accounts to a separate guide.

- The guide listed AE, AU, CH, EU, GB, HK, LI, NO, SG and US. It described automatic conversion into the default currency and required accepting payments in a currency before accruing a balance in it. (L11–26, L32)
- Accounts could add settlement currencies through Balances or the Balance Settings API using `settlement_currencies`. The linked API reference selected `2026-10-28.preview` through its `api-version` query parameter. Payout Settings also supported bank account and currency configuration. (L30–32)
- Each payout currency required a separate supported bank account in the matching currency. Manual or automatic payouts followed the configured schedule once the balance met that currency’s minimum payout amount. (L34–40)
- The capture linked to the pricing table without reproducing it. Currency-specific fees, supported bank-account countries and minimum payout amounts could not be determined from this capture. (L42–45)

> [!warning] Contradiction
> The earlier blanket statement about avoiding FX fees could suggest fee-free settlement. The November guide described potential FX savings but specified that Stripe charged the applicable fee when funds settled into a non-primary currency, before payout initiation. (L11, L44)

- [[stripe]]

## Summary

Multi-currency settlement lets Stripe accounts avoid FX conversion fees by accruing and paying out in multiple currencies. Requires one bank account per currency.

## Availability

AE, AU, CH, EU, GB, HK, LI, NO, SG, US.

## Setup

1. Dashboard → Payout Settings → **Manage Currencies** → select currencies
2. Attach one bank account per settlement currency (currency must match)
3. Balances accrue per currency; payouts follow configured schedule once minimum balance met

## Key Rules

- No FX fees for payments in configured currencies
- One bank account required per currency — currency must match
- Cannot pay out until minimum balance for that currency is reached
- Payouts follow your existing schedule (manual or automatic)

## Related Pages

- [[stripe-payouts]] — concept page (updated with multi-currency detail)
- [[source-stripe-payouts]] — main payouts reference

- [[source-stripe-connect-multi-currency-settlement#November 2026 Connect multi-currency settlement]] — Dated Connect settlement-currency and bank-account conditions.

## Raw Sources

- [[raw/stripe-payouts-multi-currency-settlement-2026-11-07|payouts/multi-currency-settlement · 2026-11-07]]

- [[stripe-payouts-multicurrency-2026]] — verbatim multi-currency settlement guide
