---
title: "Stripe — Elements without an intent"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-elements]
canonical_url: "https://docs.stripe.com/js/react_stripe_js/elements/elements_provider_without_intent"
raw_files:
  - "stripe-js-react-stripe-js-elements-elements-provider-without-intent-2026-12-29.md"
  - "stripe-js-react-stripe-js-elements-elements-provider-without-intent-2026-11-07.md"
---

## December 29, 2026 · Elements without an intent

React Stripe.js `Elements` renders children immediately. Child components must handle `null` from `useStripe()` and `useElements()` until the Stripe object and Elements instance are ready.

- Wrap the React subtree that renders the Payment Element without an Intent or Card Elements in `Elements` from `@stripe/react-stripe-js`. Pass a Stripe object or a promise resolving to one through `stripe`. Stripe recommends `loadStripe`.
- For Payment and Express Checkout Elements without an Intent, supply `mode` and a supported lowercase three-letter ISO `currency`. Supply `amount` in `payment` or `subscription` mode and omit it in `setup` mode. Use up to eight digits in the smallest currency unit for the amount due now. The minimum is 0.50 USD or equivalent. Subscription mode permits zero for coupons or free trials.
- `setupFutureUsage`, `captureMethod` and `onBehalfOf` should match the corresponding fields on the Intent used for confirmation. The top-level `captureMethod` influences available payment methods.
- Express Checkout with Amazon Pay or Klarna requires `stripe.createConfirmationToken()` instead of `stripe.createPaymentMethod()`. Manual PaymentMethod creation is incompatible with card installments. Outside Dashboard-managed methods, enabling card installments requires `payment` mode and explicit `allowedPaymentMethodTypes` or returns an error. Plan display depends on issuer and country support.
- Payment Element card brand and funding exclusions apply only on the client. Neither list can exclude every supported value.

November 7, 2026 said `Elements` rendered children once both objects were ready (lines 518–519). December 29, 2026 says children render immediately and both hooks return `null` until readiness (lines 516–517). Check both values before using them. Both dates require `amount` in `payment` and `subscription` modes, but December explicitly rules it out in `setup` mode (both lines 41–48). November listed `paymentMethodOptions.paypal.capture_method` for capture timing (lines 326–335). December retains PayPal `setup_future_usage` but omits the nested capture option (lines 326–333). Both retain top-level `captureMethod` (lines 55–58). The edits establish neither a package release boundary nor runtime removal of the PayPal option.

Evidence — [[raw/stripe-js-react-stripe-js-elements-elements-provider-without-intent-2026-12-29|Elements without an intent, December 29]] · Elements without an intent, lines 7–12. Props, lines 16–21, 33–70, 153–163, 326–333, 464–477, 497–517.

## Related

[[stripe]] · [[stripe-elements]]

## Raw Sources

- [[raw/stripe-js-react-stripe-js-elements-elements-provider-without-intent-2026-12-29|December 29, 2026 · Elements without an intent]]

- [[raw/stripe-js-react-stripe-js-elements-elements-provider-without-intent-2026-11-07|Previous November 7 capture for comparison]]

