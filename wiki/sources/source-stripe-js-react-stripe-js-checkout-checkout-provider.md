---
title: "Stripe — CheckoutElementsProvider"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/js/react_stripe_js/checkout/checkout_provider"
raw_files:
  - "stripe-js-react-stripe-js-checkout-checkout-provider-2026-12-29.md"
  - "stripe-js-react-stripe-js-checkout-checkout-provider-2026-11-07.md"
---

## December 29, 2026 · CheckoutElementsProvider

React developers wrap individual Element components in `CheckoutElementsProvider` to give nested components access to the Checkout instance and Session data. The provider separately controls saved payment method redisplay, consent collection and whether the integration can use Adaptive Pricing.

- Call `loadStripe` with your publishable key and pass the returned promise as `stripe`. Supply the Checkout Session client secret or a promise resolving to it in `options.clientSecret`. Once set, `stripe` cannot be changed.
- Under `options.elementsOptions.savedPaymentMethod`, `enableRedisplay` controls whether Elements shows the Customer’s saved payment methods. `enableSave` controls whether the Payment Element collects consent to save payment methods. Both default to `'auto'` and defaulted to `'never'` before Clover.
- `options.adaptivePricing.allowed` defaults to `false`. Using Adaptive Pricing with Checkout Elements also requires additional setup.

On November 7, 2026, line 15 listed a Stripe object or a promise resolving to one. On December 29, 2026, line 15 explicitly included `null` and promises resolving to `null`. Both versions prohibit changing `stripe` once set. The appearance link moved from the general Elements Appearance API to Checkout customization with `ui=elements`, while the styling guidance stayed the same (November 7 and December 29, lines 23–25). These edits establish no SDK rollout or change to the saved payment method defaults or Adaptive Pricing prerequisites (both dates, lines 31–36 and 45–49).

Evidence — [[raw/stripe-js-react-stripe-js-checkout-checkout-provider-2026-12-29|CheckoutElementsProvider, December 29]] · December 29, 2026, lines 7–10 for React context and initialization, Props lines 14–20 for `stripe` and `clientSecret`, 21–30 for appearance, loader and fonts, 31–36 for saved payment methods, 37–44 for address synchronization and 45–49 for Adaptive Pricing.

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-js-react-stripe-js-checkout-checkout-provider-2026-12-29|December 29, 2026 · CheckoutElementsProvider]]

- [[raw/stripe-js-react-stripe-js-checkout-checkout-provider-2026-11-07|Previous November 7 capture for comparison]]

