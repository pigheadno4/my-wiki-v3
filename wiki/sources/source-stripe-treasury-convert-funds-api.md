---
title: "Stripe — Currency Conversions API"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-treasury-currency-conversions]
canonical_url: "https://docs.stripe.com/treasury/convert-funds/api"
raw_files:
  - "stripe-treasury-convert-funds-api-2026-12-29.md"
---

## December 29, 2026 · Currency Conversions API

Stripe’s Currency Conversions API lets you convert eligible funds in your payments balance or Treasury financial accounts. Connect platforms can also convert funds on behalf of connected accounts, and converted funds become available in the destination currency immediately after completion.

- Balance eligibility, restrictions and fees apply. Check eligible amounts by currency using the payments balance or financial account retrieval endpoints. The examples use Stripe API version `2026-12-16.preview`.
- To guarantee a rate for 5 minutes, create an FX Quote for currency conversion and supply its ID in `fx_quote` when creating the conversion.
- For Connect, the connected account’s properties can determine whether Stripe bills the platform. When Stripe bills a different account, it converts the full source amount and charges the fee separately. Platforms can pass costs on to connected accounts.
- To find associated transactions, use the conversion ID as `source` for payments balance transactions or `flow` for financial account transactions.

Evidence — [[raw/stripe-treasury-convert-funds-api-2026-12-29|Currency Conversions API, December 29]] · Lines 7–19 cover balance scope, completion, rate locks and restrictions. Lines 21–69 show conversion requests, lines 71–94 cover eligible balances, lines 96–170 show locked-rate conversions, lines 172–182 cover retrieval and transaction lookup, and lines 184–188 cover Connect requests and fee allocation.

## Related

[[stripe]] · [[stripe-treasury-currency-conversions]]

## Raw Sources

- [[raw/stripe-treasury-convert-funds-api-2026-12-29|December 29, 2026 · Currency Conversions API]]

