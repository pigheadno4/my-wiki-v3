---
title: "Stripe — Checkout"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/js/embedded_checkout"
raw_files:
  - "stripe-js-embedded-checkout-2026-12-29.md"
  - "stripe-js-embedded-checkout-2026-11-07.md"
---

## December 29, 2026 · Checkout

Developers creating an embedded Checkout page with `stripe.createEmbeddedCheckoutPage(options)` must supply exactly one way to obtain the Checkout Session client secret. The December 29, 2026 Stripe.js reference documents the optional `onComplete` callback for Sessions with `redirect_on_completion` set to `if_required` or `never`.

- Prefer `fetchClientSecret() => Promise<string>` for faster loading. The direct `clientSecret` option remains documented as a deprecated alternative (lines 19–28).
- Create a DOM container and pass its CSS selector or DOM element to `checkout.mount()`. After `checkout.unmount()`, call `checkout.mount()` to reattach the instance (lines 38–48 and 56–60).
- `checkout.destroy()` removes and permanently destroys the instance. To create a replacement after the previous instance is off the DOM, call `stripe.createEmbeddedCheckoutPage` (lines 68–76).

On November 7, 2026, the reference listed both secret options, already deprecated `clientSecret` and described `onComplete` only for `if_required` (lines 19–26). On December 29, 2026, it explicitly requires exactly one secret option and includes `never` alongside `if_required` for the optional completion callback (lines 19–30). The November creation signature used `stripe.createEmbeddedCheckoutPage`, while the destruction instructions named `checkout.createEmbeddedCheckoutPage` (lines 13 and 68–72). December uses `stripe.createEmbeddedCheckoutPage` in both places and retains the prohibition on reattaching a destroyed instance (lines 13 and 72–76). These edits clarify the documented calls and conditions without establishing when runtime behavior changed.

Evidence — [[raw/stripe-js-embedded-checkout-2026-12-29|Checkout, December 29]] · December 29, 2026, lines 11–30 for creation options and completion, 38–48 for mounting, 56–60 for unmounting and 68–76 for destruction and replacement.

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-js-embedded-checkout-2026-12-29|December 29, 2026 · Checkout]]

- [[raw/stripe-js-embedded-checkout-2026-11-07|Previous November 7 capture for comparison]]

