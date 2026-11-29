---
title: "Stripe Pricing SDK (beta)"
type: concept
category: technology
tags: [stripe, stripe-js, price-localization, beta]
---

## Typed client contract

`@stripe/stripe-js@10.2.1` first declares the beta `stripe.initializePricing({pricingPolicy, detectedCurrencyOverride?})` method. It requires a string pricing policy and returns `Promise<Pricing>`. The client can get available and selected currencies, set a selected currency, resolve a price ID, or request a pricing token with an `id`.

Resolved prices include a currency, nullable `unitAmount` and `unitAmountDecimal` objects, and `minorUnitsAmountDivisor`. The `change` event is typed as empty: reread the selected currency and resolve prices again when needed rather than expecting currency data in the callback.

## Evidence boundary

The published declarations explicitly require beta access. They do not establish how a pricing policy is configured or how to redeem a pricing token, which flows accept it, or whether it replaces [[stripe-adaptive-pricing]]. The npm package does not ship the hosted implementation. See [[source-github-stripe-js]] and [[changelog-github-stripe-js]].
