---
title: "Stripe — Let customers pay in their local currency"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/adaptive-pricing?platform=android"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-adaptive-pricing-variant-446e168219-2026-12-29.md"
---

## December 29, 2026 · Let customers pay in their local currency

Stripe’s Android Mobile Checkout Elements private preview lets eligible customers choose between the integration currency and a localized currency for one-time payments through Checkout Sessions. When a customer selects a currency, Stripe updates available payment methods, handles conversion and provides the required exchange rate disclosure, while the app renders localized amounts from the latest client Session.

- Review supported regions, currencies and restrictions. Use one of your settlement currencies as the integration currency and enable Adaptive Pricing in Dashboard Payments settings or set `adaptive_pricing.enabled` to `true` when creating the Checkout Session on the server. The Payment Intents API is unsupported.
- Configure the Currency Selector Element on `CheckoutElementsController` and render it near the order total when `isCurrencySelectorAvailable` is true. Configuration alone does not establish availability. Show `displayMessage` if configuration fails.
- Collect the latest client Session and render every checkout amount from it so the UI reflects currency changes. The server-side Checkout Session retains the integration currency and exposes customer presentment separately.
- If offering Google Pay, configure the Android manifest before testing wallet payments. Adaptive Pricing does not enable the Google Pay API in the manifest.

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-adaptive-pricing-variant-446e168219-2026-12-29|Let customers pay in their local currency, December 29]] · December 29, 2026, lines 5–24 cover currency choice and private-preview limits. Android lines 26–38 cover prerequisites and client versus server currency, lines 40–52 cover server enablement, lines 54–106 cover controller configuration and errors, lines 108–140 cover conditional selector display and localized amounts, and lines 142–159 cover location-based testing.

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-adaptive-pricing-variant-446e168219-2026-12-29|December 29, 2026 · Let customers pay in their local currency]]

