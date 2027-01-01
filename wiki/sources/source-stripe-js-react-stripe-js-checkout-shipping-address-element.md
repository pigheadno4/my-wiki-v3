---
title: "Stripe — ShippingAddressElement"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/js/react_stripe_js/checkout/shipping_address_element"
raw_files:
  - "stripe-js-react-stripe-js-checkout-shipping-address-element-2026-12-29.md"
  - "stripe-js-react-stripe-js-checkout-shipping-address-element-2026-11-07.md"
---

## December 29, 2026 · ShippingAddressElement

React developers can render and update the current Checkout Session’s shipping address using `ShippingAddressElement` from `@stripe/react-stripe-js/checkout` inside `CheckoutElementsProvider`. To display a required phone field, set `phone_number_collection.enabled` to `true` on the Session and `options.fields.phone` to `always`.

- The default `auto` and explicit `never` both hide the phone field. Only one Address Element can collect a phone number at a time. While it is mounted and collecting, Checkout uses its value automatically. Do not also call `updatePhoneNumber` or pass `phoneNumber` to `confirm`. Do not pass `validation.phone.required` when creating or updating the Element.
- `onReady` receives the shipping Element instance as its only argument once fully rendered. `ExpressCheckoutElement` instead receives the ready event payload. `onLoaderStart` receives an event object containing `elementType` immediately before Stripe displays the skeleton loader.
- Autocomplete defaults to `automatic`. In certain countries, Stripe supplies a Google Maps key when the Payment Element is mounted in the same Elements group in a single-page application or the Address Element is used in an active Link session. With `google_maps_api`, provide your own `apiKey` for use only when Stripe’s key is unavailable. `disabled` turns autocomplete off. Using autocomplete entails compliance with the Google Maps Platform Acceptable Use Policy. Stripe may disable autocomplete or take other action for violations.

On November 7, 2026, the options ended with `autocomplete.apiKey`, and the reference described a ready event payload for `onReady` and an Element instance for `onLoaderStart` (lines 63–73 and 84–86). On December 29, 2026, it adds `options.fields.phone` and the restrictions on collecting and supplying phone numbers (lines 67–74). It now specifies the Element instance for shipping `onReady`, explicitly distinguishes the ready payload for `ExpressCheckoutElement`, and describes an event containing `elementType` for `onLoaderStart` (lines 79–81 and 92–94). The shipping address purpose and provider requirement remain unchanged (both dates, lines 7–10). The edits establish documented callback arguments and phone configuration without identifying a package release or rollout date.

Evidence — [[raw/stripe-js-react-stripe-js-checkout-shipping-address-element-2026-12-29|ShippingAddressElement, December 29]] · ShippingAddressElement, lines 7–10. Props, lines 21–46 for saved contacts and name display, 47–66 for autocomplete, 67–74 for phone collection, 76–98 for callbacks.

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-js-react-stripe-js-checkout-shipping-address-element-2026-12-29|December 29, 2026 · ShippingAddressElement]]

- [[raw/stripe-js-react-stripe-js-checkout-shipping-address-element-2026-11-07|Previous November 7 capture for comparison]]

