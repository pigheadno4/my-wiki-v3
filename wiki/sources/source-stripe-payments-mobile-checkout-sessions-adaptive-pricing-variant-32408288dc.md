---
title: "Stripe — Let customers pay in their local currency"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/adaptive-pricing?platform=ios"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-adaptive-pricing-variant-32408288dc-2026-12-29.md"
---

## December 29, 2026 · Let customers pay in their local currency

The December 29, 2026 iOS guide explains how to add Adaptive Pricing and the Currency Selector Element to one-time Checkout Sessions in the Mobile Checkout Elements private preview. Eligible customers can choose between the integration currency and a localized currency while Stripe discloses the exchange rate and handles conversion.

- Build mobile checkout with Checkout Sessions, review supported regions, currencies and restrictions, and use one of your settlement currencies as the integration currency. Adaptive Pricing does not support the Payment Intents API.
- Enable Adaptive Pricing in Dashboard Payments settings or set `adaptive_pricing.enabled` to `true` when creating the Session on the server.
- Configure the selector on `CheckoutElementsController` and render it near the order total when available. If `getCurrencySelectorElement()` returns `nil`, leave no space for it. Display `error.localizedDescription` for loading failures.
- Observe the controller and render every amount from the latest `CheckoutElementsController.session`. Currency selection updates the shared client Session, available payment methods and other Session-backed Elements. The server-side Session retains the integration currency and exposes presentment context separately.

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-adaptive-pricing-variant-32408288dc-2026-12-29|Let customers pay in their local currency, December 29]] · Lines 5–24 cover eligibility and preview limits. Lines 26–50 cover iOS prerequisites, Session behavior and server settings. Lines 52–144 cover controller configuration and loading errors. Lines 146–195 cover selector placement, UIKit height changes and absent selectors. Lines 197–245 cover localized amounts in UIKit and SwiftUI. Lines 247–264 cover testing with a `+location_XX` email suffix and a valid two-letter ISO country code.

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-adaptive-pricing-variant-32408288dc-2026-12-29|December 29, 2026 · Let customers pay in their local currency]]

