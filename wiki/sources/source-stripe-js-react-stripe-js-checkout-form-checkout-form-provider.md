---
title: "Stripe — CheckoutFormProvider"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/js/react_stripe_js/checkout_form/checkout_form_provider"
raw_files:
  - "stripe-js-react-stripe-js-checkout-form-checkout-form-provider-2026-12-29.md"
  - "stripe-js-react-stripe-js-checkout-form-checkout-form-provider-2026-11-07.md"
---

## December 29, 2026 · CheckoutFormProvider

React developers can pass `null` directly to `CheckoutFormProvider` through its `stripe` prop or supply a promise that resolves to `null`. The provider initializes the embedded form SDK so nested components can render `CheckoutForm` and access Checkout Session data.

Call `loadStripe` from `@stripe/stripe-js` with your publishable key and pass the returned promise as `stripe`. Supply the Checkout Session client secret or a promise resolving to it as `options.clientSecret`. Once set, `stripe` cannot be changed. The embedded form supports appearance customization but does not support `rules`.

On November 7, 2026, line 15 listed a Stripe object or a promise resolving to one. On December 29, 2026, line 15 explicitly added direct `null` and promises resolving to `null` while retaining the restriction on changing `stripe` once set. The edit does not establish when SDK support began. The appearance link moved from the Elements Appearance API to Checkout customization with `ui=checkout-form`. Both captures retain the same styling limits, including the exclusion of `rules` (November 7 and December 29, lines 21–24).

Evidence — [[raw/stripe-js-react-stripe-js-checkout-form-checkout-form-provider-2026-12-29|CheckoutFormProvider, December 29]] · December 29, 2026 · CheckoutFormProvider, lines 7–10 and Props, lines 14–24. Loader, fonts and saved payment method options appear in lines 25–35.

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-js-react-stripe-js-checkout-form-checkout-form-provider-2026-12-29|December 29, 2026 · CheckoutFormProvider]]

- [[raw/stripe-js-react-stripe-js-checkout-form-checkout-form-provider-2026-11-07|Previous November 7 capture for comparison]]

