---
title: "November 2026 Connect multiple currencies"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/currencies"
raw_files:
  - "stripe-connect-currencies-2026-11-07.md"
tags: [stripe, connect, currencies, fx, transfers]
---

## November 2026 Connect multiple currencies

The November 7, 2026 [[stripe|Stripe]] Connect guide describes FX when a funds flow begins and ends in different currencies. It lists payments, transfers, payouts, and application fees. For a payment, compare presentment and settlement currency. For a transfer, compare the sending platform balance's currency and the receiving connected-account balance's currency. Stripe's 135+ processing currencies refer to charges, and the guide supplies no corresponding Connect route or country matrix (raw lines 7–11).

### Exchange rate

For Stripe-provided conversion, Stripe generally uses the average of buy and sell prices from third-party pricing data, known as the mid-market rate. Fees follow Stripe pricing. Stripe might instead use its sourcing rate, for example when a government mandates a new rate or when rates from its providers differ significantly. Stripe says it will provide additional notice if it takes rare other mitigation actions. The capture supplies no exact quote, fee, payout or application-fee conversion formula (raw lines 17–19).

## Related Pages

- [[source-stripe-currencies#Currency roles and API amounts]] and [[stripe-currencies#Three Currency Concepts]] — Currency roles and amount conventions.
- [Adaptive Pricing](https://docs.stripe.com/connect/currencies/adaptive-pricing.md) and [FX Quotes API](https://docs.stripe.com/connect/currencies/fx-quotes-api.md) — Separate local presentment and exchange rate options (raw lines 13–15).

## Raw Sources

- [[raw/stripe-connect-currencies-2026-11-07|Connect multiple currencies, captured 2026-11-07]]
