---
title: "Stripe — Settle in additional currencies"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/currencies/settlement-payouts"
raw_files:
  - "stripe-payments-currencies-settlement-payouts-2026-12-29.md"
  - "stripe-payments-currencies-settlement-payouts-2026-11-07.md"
tags: [stripe, currencies]
---

## December 29, 2026 · Settle in additional currencies

Stripe charges the applicable multi-currency settlement fee when funds settle in a non-primary currency, before payout. Receiving payouts in that currency requires a supported bank account in the same currency.

- Under default settlement, Stripe converts incoming funds to the home country’s default currency. You can enable additional settlement currencies in the Dashboard. When settling in a currency other than the Stripe account country’s primary currency, Stripe applies processing fees in the settlement currency. (L11–21)
- If a currency balance has no associated bank account, requesting a manual payout in that currency triggers conversion to the default bank account’s currency if the specified balance has sufficient funds. (L27–40)
- Stripe converts its own fees in currencies without a linked bank account to the default settlement currency when incurred, before charging you. This conversion uses the baseline exchange rate without an additional fee. The 0.5% Billing rate is hypothetical. (L42–46)

On November 7, 2026 (L25), the guide described payout fees for currencies other than the recipient bank country’s primary currency and for certain non-domestic payouts. On December 29, 2026 (L25), it replaced those statements with the timing of the applicable multi-currency settlement fee and directed readers to separate payout fee guidance. Account for that fee at settlement. The revision does not establish that other payout fees ended.

Evidence — [[raw/stripe-payments-currencies-settlement-payouts-2026-12-29|Settle in additional currencies, December 29]] · Send payouts in local currencies, L25–40. Conversions on Stripe fees, L44–46.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide explains how settlement and payout currencies affect processing and payout fees, how manual payouts work without a matching bank account, and how Stripe converts its own fees.

## Key takeaways and detail locators

- Under default settlement, Stripe converts incoming currencies to the home country’s default currency before settlement. When multiple bank accounts support a currency, Stripe uses the account marked `default_for_currency` for settlement and payouts. Additional settlement currencies can be enabled or disabled in the Dashboard. (L11–19)
- Processing fees depend on the Stripe account country. When settlement uses a currency other than that country’s primary currency, Stripe applies processing fees in the settlement currency. (L21)
- Payout fees depend on the recipient bank account’s country. A payout in a currency other than that country’s primary currency incurs a fee. Certain payouts to non-domestic bank accounts also incur a fee. (L23–25)
- Receiving payouts in a settlement currency requires a supported bank account in that currency. If a balance has no associated bank account, a manual payout requested in that currency triggers conversion to the default bank account’s currency, provided the specified currency balance has sufficient funds. (L27–38)
- If you enabled a settlement currency by mistake, you can use a manual payout to receive the funds in your default currency, then disable the unintended currency to prevent further accumulation. (L40)
- When you incur a Stripe fee in a currency without a linked bank account, Stripe converts the fee to your default settlement currency at the time you incur it, before charging you. The baseline exchange rate and absence of an additional conversion fee apply specifically to this Stripe fee conversion. The 0.5% Billing fee is illustrative. (L42–44)

## Related

- [[stripe]]
- [[stripe-currencies]]

## Raw Sources

- [[raw/stripe-payments-currencies-settlement-payouts-2026-12-29|December 29, 2026 · Settle in additional currencies]]

- [[raw/stripe-payments-currencies-settlement-payouts-2026-11-07|payments/currencies/settlement-payouts · 2026-11-07]]
