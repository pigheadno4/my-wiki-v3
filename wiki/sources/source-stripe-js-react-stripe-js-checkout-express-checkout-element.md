---
title: "Stripe — ExpressCheckoutElement"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/js/react_stripe_js/checkout/express_checkout_element"
raw_files:
  - "stripe-js-react-stripe-js-checkout-express-checkout-element-2026-12-29.md"
  - "stripe-js-react-stripe-js-checkout-express-checkout-element-2026-11-07.md"
---

## December 29, 2026 · ExpressCheckoutElement

The December 29, 2026 React Checkout reference documents one row of one-click payment buttons by default, with remaining buttons in the overflow menu. Render `ExpressCheckoutElement` from `@stripe/react-stripe-js/checkout` inside `CheckoutElementsProvider`.

- Set `options.layout.overflow` to `never` to display every eligible button without a menu. Do not combine it with a positive `maxRows`. The default `maxColumns` of `0` still means unlimited.
- `paymentMethods` merges with Dashboard and Checkout Session availability rules. Apple Pay and Google Pay default to `auto`, which requires a supported platform and Stripe's assessment that display benefits conversion. `always` still requires a supported platform and is required for Apple Pay on non-Safari desktop browsers.
- `onReady` receives the ready event payload when this component finishes rendering. Use `onConfirm` to handle confirmation. In some browsers, dismissal after authorization can trigger `onCancel` after `onConfirm`. If you use cancellation to cancel the customer's order, also refund the payment you just created.

On November 7, 2026, `maxRows` defaulted to `0`, described as unlimited. On December 29, 2026, the same value renders one row with the default `overflow` of `auto`, and remaining buttons move into the menu. Both prohibit positive `maxRows` with `overflow: 'never'` (both lines 42–51). December adds `klarna` under `paymentMethods` while retaining the Dashboard and Checkout Session conditions (November lines 58–79, December lines 58–80). Both specify a ready event payload for `ExpressCheckoutElement`. December explicitly distinguishes it from the usual Element instance (November lines 94–96, December lines 95–97). These edits establish no package release or live rollout date.

Evidence — [[raw/stripe-js-react-stripe-js-checkout-express-checkout-element-2026-12-29|ExpressCheckoutElement, December 29]] · ExpressCheckoutElement, lines 5–9. Props, lines 20–41 for button styling, 42–51 for layout, 52–80 for ordering and method availability, 82–97 for confirmation, cancellation and readiness, and 99–109 for focus, escape and load errors.

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-js-react-stripe-js-checkout-express-checkout-element-2026-12-29|December 29, 2026 · ExpressCheckoutElement]]

- [[raw/stripe-js-react-stripe-js-checkout-express-checkout-element-2026-11-07|Previous November 7 capture for comparison]]

