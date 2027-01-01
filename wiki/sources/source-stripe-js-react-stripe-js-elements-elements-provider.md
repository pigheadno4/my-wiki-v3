---
title: "Stripe — Elements"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-elements]
canonical_url: "https://docs.stripe.com/js/react_stripe_js/elements/elements_provider"
raw_files:
  - "stripe-js-react-stripe-js-elements-elements-provider-2026-12-29.md"
  - "stripe-js-react-stripe-js-elements-elements-provider-2026-11-07.md"
---

## December 29, 2026 · Elements

The standard `@stripe/react-stripe-js` provider `Elements` renders children immediately. Child components must account for `useStripe()` and `useElements()` returning `null` until both instances are ready.

- Wrap the React subtree that renders individual Elements. The `stripe` prop accepts a Stripe object, `null`, or a promise resolving to either. Stripe recommends the return value of `loadStripe` (lines 7–9, 16–18).
- For the Intent-based integration, the Payment Element and Contact Details Element require `options.clientSecret` from a PaymentIntent or SetupIntent. Stripe directs developers creating a Payment Element without an Intent to a separate provider reference (lines 11–12, 33–36).
- With `paymentMethodCreation`, Express Checkout does not support `stripe.createPaymentMethod` for Amazon Pay or Klarna. Use `stripe.createConfirmationToken` instead. Card installments are also unsupported and can suppress plan selection or raise an error when manually enabled through `paymentMethodOptions` (lines 66–71).
- Register custom payment methods in the Dashboard. Their `options` and `payment` fields are mutually exclusive. Stripe deprecates `externalPaymentMethodTypes` in favor of `customPaymentMethods` (lines 72–95).
- Payment Element card brand and funding type exclusions provide client-side validation only. Neither list can exclude every supported value in its category (lines 96–113).

November 7, 2026 listed a Stripe object or a promise resolving to one and said `Elements` rendered children once both instances were ready (lines 16–18, 115–116). December 29, 2026 explicitly includes `null` as a direct or resolved value and says children render immediately while both hooks return `null` until readiness (lines 16–18, 115–116). Both captures recommend `loadStripe` and retain the same Intent requirements and separate route for a Payment Element without an Intent (lines 11–12, 18, 33–36). The wording changes do not establish when any SDK implementation changed.

Evidence — [[raw/stripe-js-react-stripe-js-elements-elements-provider-2026-12-29|Elements, December 29]] · December 29, 2026, `Elements` lines 7–12 and `Props` lines 16–18, 20–65, 66–95, 96–113 and 115–116.

## Related

[[stripe]] · [[stripe-elements]]

## Raw Sources

- [[raw/stripe-js-react-stripe-js-elements-elements-provider-2026-12-29|December 29, 2026 · Elements]]

- [[raw/stripe-js-react-stripe-js-elements-elements-provider-2026-11-07|Previous November 7 capture for comparison]]

