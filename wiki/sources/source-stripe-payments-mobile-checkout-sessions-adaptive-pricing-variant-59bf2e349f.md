---
title: "Stripe — Let customers pay in their local currency"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/adaptive-pricing?platform=react-native"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-adaptive-pricing-variant-59bf2e349f-2026-12-29.md"
---

## December 29, 2026 · Let customers pay in their local currency

Stripe’s React Native guide covers Adaptive Pricing and the Currency Selector Element for one-time payments in the Mobile Checkout Elements private preview. Eligible customers can choose between the integration currency and a localized currency, with Stripe handling conversion, exchange rate disclosure and payment method updates.

- Build a mobile checkout with Checkout Sessions and review supported regions, currencies and restrictions. Adaptive Pricing does not support the Payment Intents API. Use one of your settlement currencies as the integration currency.
- Enable Adaptive Pricing in Dashboard Payments settings or set `adaptive_pricing.enabled` to `true` when creating the Session on your server. Return `currencySelectorElement` from `getConfiguration` and pass the configuration to `useCheckoutElements` before displaying checkout.
- Render one `CheckoutCurrencySelectorElementView` near the total when available. Leave no space when `checkout.currencySelectorElement` is `null`. If loading fails, display the error’s `localizedMessage`.
- Display every amount from the latest client Session using its localized `amount` strings. Currency selection updates the shared Session and Session-backed Elements. The server-side Checkout Session retains the integration currency and exposes presentment separately.
- If offering Google Pay on Android, complete its manifest setup before wallet testing. Adaptive Pricing does not enable the Google Pay API in the manifest.

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-adaptive-pricing-variant-59bf2e349f-2026-12-29|Let customers pay in their local currency, December 29]] · December 29, 2026 capture, lines 5–26 for purpose, preview access and payment limits, 29–38 for prerequisites and Session behavior, 40–52 for server enablement, 54–109 for React Native configuration and loading errors, 111–141 for conditional selector rendering, 143–166 for localized amounts and 168–185 for location-based testing with a `+location_XX` email suffix and valid two-letter ISO country code.

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-adaptive-pricing-variant-59bf2e349f-2026-12-29|December 29, 2026 · Let customers pay in their local currency]]

