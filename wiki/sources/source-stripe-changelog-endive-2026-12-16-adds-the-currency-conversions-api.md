---
title: "Stripe — Adds the Currency Conversions API"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/adds-the-currency-conversions-api"
raw_files:
  - "stripe-changelog-endive-2026-12-16-adds-the-currency-conversions-api-2026-12-29.md"
---

## December 29, 2026 · Adds the Currency Conversions API

Stripe’s `2026-12-16.preview` release adds programmatic currency conversion in a payments balance or financial account and changes the request and response contract for private-preview integrations. Stripe charges a fee per conversion, and converted funds become immediately available in the destination currency when the conversion completes.

- The `Currency Conversions API` supports create, list and retrieve operations. Connect platforms can convert funds in connected accounts’ balances even when those accounts lack Dashboard access.
- For payments-balance conversions, set `balance_type=payments`. Check `available.for_currency_conversion.amount` and `available.for_currency_conversion.to_currencies` through the `Balances API` for the convertible amount and destination currencies.
- Read the fee-exclusive exchange rate from `base_rate`. Returned `from.amount` includes fees collected from the source balance. When creating a currency conversion in a financial account, supplied `from.amount` now determines the total source-balance debit, including fees collected from that balance, matching payments-balance conversions. Fees collected from another balance remain additional.
- For conversion FX quotes, send and expect `usage.type=currency_conversion`. To lock the rate, set `lock_duration=five_minutes` and pass the quote ID as `fx_quote` when creating the conversion. Five minutes is the maximum.
- Review changed create and retrieve error codes, including the newly listed `fx_quote_expired` code. Upgrade request and webhook API versions and test the integration, including Connect if used.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-adds-the-currency-conversions-api-2026-12-29|Adds the Currency Conversions API, December 29]] · What’s new L7–13, Why is this a breaking change? L15–24, Impact L26–30, Changes L32–200, Upgrade L202–290.

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-adds-the-currency-conversions-api-2026-12-29|December 29, 2026 · Adds the Currency Conversions API]]

