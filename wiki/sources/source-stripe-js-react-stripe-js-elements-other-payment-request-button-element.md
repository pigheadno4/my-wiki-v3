---
title: "Stripe — PaymentRequestButtonElement"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-payment-request]
canonical_url: "https://docs.stripe.com/js/react_stripe_js/elements/other/payment_request_button_element"
raw_files:
  - "stripe-js-react-stripe-js-elements-other-payment-request-button-element-2026-12-29.md"
  - "stripe-js-react-stripe-js-elements-other-payment-request-button-element-2026-11-07.md"
---

## December 29, 2026 · PaymentRequestButtonElement

The deprecated React `PaymentRequestButtonElement` is unsupported in Stripe.js `endive` or later or `@stripe/react-stripe-js` 7.0.0 or later. The December 29, 2026 reference documents continued use with Stripe.js `dahlia` or earlier and `@stripe/react-stripe-js` 6.x and directs developers to migrate to the Express Checkout Element.

- React developers configure `options.paymentRequest` with a `PaymentRequest` object to display Apple Pay, Google Pay, Link (Onelink in the UK) or browser-based payment request buttons.
- When the customer clicks the button, `onClick` receives the click event payload. Once the button is fully rendered, `onReady` receives only the Element instance. The ready event payload applies to `ExpressCheckoutElement` instead.
- If supplied, `options.style` must contain a single `paymentRequestButton` field. Unsupported wallet button types fall back to `default`. The theme defaults to `dark`, and height accepts `px` values.

On November 7, 2026, the reference marked the component deprecated and recommended Express Checkout without specifying version cutoffs. On December 29, 2026, it retained that advice and added the Stripe.js `endive` and React package 7.0.0 cutoffs and the continuing `dahlia` or earlier and React 6.x combination (both captures, line 7). The `onClick` link changed from `type=expressCheckoutElement` to `type=paymentRequestButton`, while the customer click trigger and payload description stayed the same (both captures, lines 66–68). November described `onReady` as receiving a ready event payload. December specifies the Element instance as its only argument after rendering and reserves the payload wording for `ExpressCheckoutElement` (both captures, lines 70–72). These edits clarify the documented callback contracts without establishing when runtime behavior changed.

Evidence — [[raw/stripe-js-react-stripe-js-elements-other-payment-request-button-element-2026-12-29|PaymentRequestButtonElement, December 29]] · December 29, 2026, `PaymentRequestButtonElement`, lines 7–10. `Props`, lines 21–42 for state classes, 43–64 for styling and `paymentRequest`, and 66–78 for callbacks.

## Related

[[stripe]] · [[stripe-payment-request]]

## Raw Sources

- [[raw/stripe-js-react-stripe-js-elements-other-payment-request-button-element-2026-12-29|December 29, 2026 · PaymentRequestButtonElement]]

- [[raw/stripe-js-react-stripe-js-elements-other-payment-request-button-element-2026-11-07|Previous November 7 capture for comparison]]

