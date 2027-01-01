---
title: "Stripe — PaymentElement"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-elements]
canonical_url: "https://docs.stripe.com/js/react_stripe_js/elements/payment_element"
raw_files:
  - "stripe-js-react-stripe-js-elements-payment-element-2026-12-29.md"
  - "stripe-js-react-stripe-js-elements-payment-element-2026-11-07.md"
---

## December 29, 2026 · PaymentElement

For `PaymentElement` from `@stripe/react-stripe-js`, use `onReady` to access the fully rendered Element instance and `onLoaderStart` to read `elementType` from the loader event. Render the component inside an `Elements` provider to collect customer payment details.

- `onReady` receives the Element instance as its sole argument. `ExpressCheckoutElement` is the exception and receives the ready event payload. `onLoaderStart` fires immediately before Stripe displays the skeleton loader.
- Set `options.layout` to `'auto'` for Stripe-selected layout, or choose `'accordion'` or `'tabs'`. A type alone uses its associated defaults. Only accordion supports `radios`, which defaults to `'auto'`.
- Supply billing data disabled with `never` to `stripe.confirmPayment` or Stripe will reject the payment. Optional address fields omitted by `if_required` need no resubmission. Disabling address collection can adversely affect authorization rates and network fees for users on network cost plus pricing.
- Wallet contact requests are independent of billing field collection. PayPal supplies no phone number even when requested. Google Pay and Link provide one on a best-effort basis.
- For `applePay.deferredPaymentRequest`, supply `freeCancellationDate` and `freeCancellationDateTimeZone` together if either is set. Use a tz database name for the zone.

November 7, 2026 described `onReady` as receiving the ready event payload and `onLoaderStart` as receiving the Element instance. December 29, 2026 documents the instance as the sole `PaymentElement` ready argument, reserves the ready payload exception for `ExpressCheckoutElement`, and describes a loader event containing `elementType`. Callback timing is unchanged (November lines 282–284, 295–297 and December lines 284–286, 297–299). November listed `'accordion'` and `'tabs'`. December adds explicit `'auto'` layout selection by Stripe while retaining type-specific defaults (both line 24). Both require the Apple Pay deferred cancellation date and zone together when either is supplied. December clarifies the tz database format and gives examples (November lines 254–268 and December lines 254–270). These edits establish revised documentation without identifying an SDK release, runtime rollout or new layout default.

Evidence — [[raw/stripe-js-react-stripe-js-elements-payment-element-2026-12-29|PaymentElement, December 29]] · PaymentElement, lines 7–10. Props, lines 21–51 for layout, 99–136 and 148–171 for billing collection, 204–232 for wallets, 254–270 for Apple Pay deferred requests and 281–302 for callbacks.

## Related

[[stripe]] · [[stripe-elements]]

## Raw Sources

- [[raw/stripe-js-react-stripe-js-elements-payment-element-2026-12-29|December 29, 2026 · PaymentElement]]

- [[raw/stripe-js-react-stripe-js-elements-payment-element-2026-11-07|Previous November 7 capture for comparison]]

