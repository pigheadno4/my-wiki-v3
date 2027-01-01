---
title: "Stripe — Set the view on the embedded form"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/js/custom_checkout/checkout_form_set_view"
raw_files:
  - "stripe-js-custom-checkout-checkout-form-set-view-2026-12-29.md"
  - "stripe-js-custom-checkout-checkout-form-set-view-2026-11-07.md"
---

## December 29, 2026 · Set the view on the embedded form

Stripe.js developers can use `checkoutForm.setView(viewIndex)` to switch the active view of an embedded form in the private-preview `compact` layout. The December 29 reference permits index zero and requires `canNavigate: true` on the selected view.

Use the `views` array from the embedded form’s `change` event. Pass a nonnegative integer identifying an entry whose `canNavigate` value is `true`. The method requires `options[layout]` to be `'compact'`. Stripe links to an access request for this layout.

November 7, 2026, lines 12–15 required a positive integer index and `enabled: true`. December 29, 2026, lines 12–15 specify a nonnegative integer index and `canNavigate: true`. Developers can therefore include index zero when checking eligible views and should check `canNavigate` for navigation. Both captures retain the same method signature and compact-only private-preview restriction (lines 7–10). The wording does not establish when runtime behavior changed or whether `enabled` was removed.

Evidence — [[raw/stripe-js-custom-checkout-checkout-form-set-view-2026-12-29|Set the view on the embedded form, December 29]] · Set the view on the embedded form, lines 7–15

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-js-custom-checkout-checkout-form-set-view-2026-12-29|December 29, 2026 · Set the view on the embedded form]]

- [[raw/stripe-js-custom-checkout-checkout-form-set-view-2026-11-07|Previous November 7 capture for comparison]]

