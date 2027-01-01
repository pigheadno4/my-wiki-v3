---
title: "Stripe — ExpressCheckoutElement"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-express-checkout-element]
canonical_url: "https://docs.stripe.com/js/react_stripe_js/elements/express_checkout_element"
raw_files:
  - "stripe-js-react-stripe-js-elements-express-checkout-element-2026-12-29.md"
  - "stripe-js-react-stripe-js-elements-express-checkout-element-2026-11-07.md"
---

## December 29, 2026 · ExpressCheckoutElement

With the default `layout.maxRows` of `0` and `overflow` of `auto`, React’s `ExpressCheckoutElement` renders one row and moves remaining buttons into the overflow menu. To display every eligible button without a menu, set `overflow: 'never'` and leave `maxRows` at `0`.

- Render `ExpressCheckoutElement` from `@stripe/react-stripe-js` inside an `Elements` provider. A positive `maxRows` is incompatible with `overflow: 'never'`. `maxColumns` still defaults to `0` for unlimited columns.
- After rendering, `onReady` receives the ready event payload instead of the Element instance.
- `billingAddressRequired` defaults to `false` when creation options include `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired`, `shippingRates`, `emailRequired`, `applePay`, `lineItems` or `business`. For later updates, only `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired` and `emailRequired` trigger that default. Otherwise it defaults to `true`. An explicit boolean overrides the default.
- When `shippingAddressRequired` is `true`, supply valid `shippingRates` at creation or in `click` or `shippingaddresschange`. The first rate is the default. PayPal displays only the first 10 rates.
- Some browsers allow dismissal after authorization, so `cancel` can follow `confirm`. If you cancel the customer’s order on `cancel`, also refund the payment you just created.

On November 7, 2026, `maxRows: 0` was described as unlimited. On December 29, 2026, it means one row with automatic overflow. Both captures prohibit a positive row limit with `overflow: 'never'` (both dates, lines 114–120). November listed seven creation options that default billing address collection to `false`. December adds `shippingRates` at creation and specifies four options for later updates (both dates, lines 73–81). Both give `onReady` the ready event payload for this component. December makes the exception to the general Element-instance rule explicit (both dates, lines 219–221). The Apple Pay recurring, deferred and automatic reload descriptions shorten the request wording without changing the listed fields (both dates, lines 26–72). These edits do not establish an SDK release or runtime rollout.

Evidence — [[raw/stripe-js-react-stripe-js-elements-express-checkout-element-2026-12-29|ExpressCheckoutElement, December 29]] · ExpressCheckoutElement, lines 5–9. Props, lines 20–81 for Apple Pay requests and billing defaults, 111–120 for layout, 128–163 for payment method display, 164–198 for phone and shipping options, and 200–233 for callbacks and cancellation precautions.

## Related

[[stripe]] · [[stripe-express-checkout-element]]

## Raw Sources

- [[raw/stripe-js-react-stripe-js-elements-express-checkout-element-2026-12-29|December 29, 2026 · ExpressCheckoutElement]]

- [[raw/stripe-js-react-stripe-js-elements-express-checkout-element-2026-11-07|Previous November 7 capture for comparison]]

