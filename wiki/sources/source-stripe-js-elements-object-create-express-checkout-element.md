---
title: "Stripe — Create the Express Checkout Element"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-express-checkout-element]
canonical_url: "https://docs.stripe.com/js/elements_object/create_express_checkout_element"
raw_files:
  - "stripe-js-elements-object-create-express-checkout-element-2026-12-29.md"
  - "stripe-js-elements-object-create-express-checkout-element-2026-11-07.md"
---

## December 29, 2026 · Create the Express Checkout Element

With ordinary Stripe.js `elements.create('expressCheckout', options)`, the default `layout.maxRows` of `0` renders one row under automatic overflow and moves remaining buttons into the overflow menu. Set `overflow: 'never'` without a positive `maxRows` to display every eligible button without that menu.

- `maxColumns` defaults to `0` for unlimited columns. Button height defaults to 44 px and accepts 40–55 px. Elements determines the default themes from the appearance settings (lines 83–114).
- `billingAddressRequired` defaults to `false` when creation includes `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired`, `shippingRates`, `emailRequired`, `applePay`, `lineItems` or `business`. Later updates trigger this default with `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired` or `emailRequired`. Otherwise it defaults to `true`. An explicit boolean overrides the default. Stripe recommends collecting billing addresses for fraud prevention (lines 67–75).
- Set `shippingAddressRequired` to `true` to collect the customer's shipping address. You must then supply valid `shippingRates` at creation or through `click` or `shippingaddresschange`. All countries are allowed by default. Optionally restrict destinations with `allowedShippingCountries` using two-letter country codes. The first rate is the default and PayPal displays only the first 10 (lines 16–19 and 164–171).
- Set `phoneNumberRequired` to `true` to request the customer's phone number. PayPal supplies none and Google Pay makes a best effort without guaranteeing a number (lines 158–163).
- Method display depends on Dashboard configuration. Apple Pay and Google Pay default to `auto` on supported platforms when Stripe judges display advantageous for conversion. `always` can prompt sign-in on supported browsers and is required for non-Safari desktop Apple Pay. Use `never` to suppress a method (lines 122–151).
- Apple Pay recurring, deferred and automatic reload requests pass through to the Apple Pay API. For deferred payments, supplying either `freeCancellationDate` or `freeCancellationDateTimeZone` requires the other (lines 20–66).

On November 7, 2026, the ordinary creation reference described `maxRows: 0` as unlimited. On December 29, 2026, it specifies one row with the default `overflow: 'auto'`, with remaining buttons in the menu. Both retain unlimited columns at `maxColumns: 0` and prohibit positive `maxRows` with `overflow: 'never'` (both captures, lines 105–114). November listed seven creation options that defaulted `billingAddressRequired` to `false`. December adds `shippingRates` at creation and explicitly covers later updates with `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired` or `emailRequired`. The otherwise-true default and explicit override remain (both captures, lines 67–75). December shortens the descriptions of the three Apple Pay requests without changing their listed fields or cancellation pairing (both captures, lines 20–66). These edits establish no SDK release boundary or runtime rollout date.

Evidence — [[raw/stripe-js-elements-object-create-express-checkout-element-2026-12-29|Create the Express Checkout Element, December 29]] · Create the Express Checkout Element, December 29, 2026, lines 7–19 for creation and shipping countries, 20–66 for Apple Pay requests, 67–75 for billing defaults, 83–114 for buttons and layout, 122–157 for method display and ordering, and 158–192 for phone and shipping options.

## Related

[[stripe]] · [[stripe-express-checkout-element]]

## Raw Sources

- [[raw/stripe-js-elements-object-create-express-checkout-element-2026-12-29|December 29, 2026 · Create the Express Checkout Element]]

- [[raw/stripe-js-elements-object-create-express-checkout-element-2026-11-07|Previous November 7 capture for comparison]]

