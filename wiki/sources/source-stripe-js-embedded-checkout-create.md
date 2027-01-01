---
title: "Stripe — Create an embedded Checkout instance"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/js/embedded_checkout/create"
raw_files:
  - "stripe-js-embedded-checkout-create-2026-12-29.md"
  - "stripe-js-embedded-checkout-create-2026-11-07.md"
---

## December 29, 2026 · Create an embedded Checkout instance

When calling `stripe.createEmbeddedCheckoutPage(options)` in the browser, supply exactly one way to obtain the Checkout Session’s client secret. Stripe.js calls the optional `onComplete` callback on Session completion when `redirect_on_completion` is `if_required` or `never`.

Prefer `fetchClientSecret() => Promise<string>`, which resolves with the Checkout Session’s client secret. Stripe recommends it for faster loading. The deprecated `clientSecret` option still lets you pass the secret directly. Omit `fetchClientSecret` if you use it.

November 7, 2026 listed both secret options and already deprecated `clientSecret` in favor of `fetchClientSecret`, but did not explicitly require exactly one. It mentioned only `if_required` for `onComplete` (lines 13–20). December 29, 2026 explicitly requires one secret option and prohibits passing both (lines 13–22). It also names `never` alongside `if_required` for the optional completion callback (lines 23–24). The edits do not establish when runtime behavior changed.

Evidence — [[raw/stripe-js-embedded-checkout-create-2026-12-29|Create an embedded Checkout instance, December 29]] · Lines 7–9 for instance creation, 13–22 for the client secret options and 23–24 for `onComplete`.

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-js-embedded-checkout-create-2026-12-29|December 29, 2026 · Create an embedded Checkout instance]]

- [[raw/stripe-js-embedded-checkout-create-2026-11-07|Previous November 7 capture for comparison]]

