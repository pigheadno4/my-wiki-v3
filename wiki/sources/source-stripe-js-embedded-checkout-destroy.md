---
title: "Stripe — Destroy embedded Checkout"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/js/embedded_checkout/destroy"
raw_files:
  - "stripe-js-embedded-checkout-destroy-2026-12-29.md"
  - "stripe-js-embedded-checkout-destroy-2026-11-07.md"
---

## December 29, 2026 · Destroy embedded Checkout

`checkout.destroy()` removes embedded Checkout from the DOM and permanently destroys that instance. To create a replacement after unmounting the previous instance, call `stripe.createEmbeddedCheckoutPage`.

In the Stripe.js browser integration, call `destroy()` on the embedded Checkout instance. A destroyed instance cannot be reattached to the DOM. Call the creation method on the `stripe` object.

The November 7, 2026 Destroy reference named `checkout.createEmbeddedCheckoutPage` for creating a replacement after unmounting the previous instance (lines 12–13). The December 29, 2026 reference names `stripe.createEmbeddedCheckoutPage` for that same step (lines 12–13), resolving which object to call. Both captures retain `checkout.destroy()` and the prohibition on reattaching a destroyed instance (lines 7–10). The wording change does not establish an SDK runtime change.

Evidence — [[raw/stripe-js-embedded-checkout-destroy-2026-12-29|Destroy embedded Checkout, December 29]] · Destroy embedded Checkout, lines 7–10 and 12–13

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-js-embedded-checkout-destroy-2026-12-29|December 29, 2026 · Destroy embedded Checkout]]

- [[raw/stripe-js-embedded-checkout-destroy-2026-11-07|Previous November 7 capture for comparison]]

