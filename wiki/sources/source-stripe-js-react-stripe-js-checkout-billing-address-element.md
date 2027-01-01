---
title: "Stripe — BillingAddressElement"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/js/react_stripe_js/checkout/billing_address_element"
raw_files:
  - "stripe-js-react-stripe-js-checkout-billing-address-element-2026-12-29.md"
  - "stripe-js-react-stripe-js-checkout-billing-address-element-2026-11-07.md"
---

## December 29, 2026 · BillingAddressElement

React developers can use `BillingAddressElement` from `@stripe/react-stripe-js/checkout` inside `CheckoutElementsProvider` to render and update the current Checkout Session’s billing address. The December 29 reference explains how to collect a required phone number and which arguments the readiness and loader callbacks receive.

- Set `options.fields.phone` to `always` only when the Checkout Session has `phone_number_collection.enabled` set to `true`. The default `auto` and explicit `never` both hide the field. A displayed phone field is required. Omit `validation.phone.required` when creating or updating the Element.
- Only one Address Element can collect a phone number at a time. While it is mounted and collecting, Checkout uses its value automatically. Do not also call `updatePhoneNumber` or pass `phoneNumber` to `confirm`.
- Once rendering finishes, `onReady` receives the Element instance as its sole argument. `ExpressCheckoutElement` receives the ready event payload instead. Just before the skeleton loader appears, `onLoaderStart` receives an event object containing `elementType`.
- Autocomplete defaults to `automatic`. In certain countries Stripe supplies a Google Maps key when the Payment Element is mounted in the same Elements group in a single-page application or the Address Element is used in an active Link session. With `google_maps_api`, supply your own key, which is used only when Stripe’s key is unavailable. Using autocomplete entails compliance with the Google Maps Platform Acceptable Use Policy. Stripe may disable autocomplete or take other action for violations.

On November 7, 2026, the reference listed a saved contact’s `phone` but omitted `fields.phone` controls, described `onReady` as receiving the ready event payload and assigned the Element instance to `onLoaderStart` (lines 23–40, 63–73, 84–86). On December 29, 2026, it documents the required phone field, Session prerequisite and single-collector restrictions. It assigns the Element instance to `onReady` except for `ExpressCheckoutElement`, and an event containing `elementType` to `onLoaderStart` (lines 67–74, 79–81, 92–94). The provider requirement remains unchanged (both dates, lines 7–10). These edits do not identify a package release or establish when runtime behavior changed.

Evidence — [[raw/stripe-js-react-stripe-js-checkout-billing-address-element-2026-12-29|BillingAddressElement, December 29]] · December 29, 2026, lines 7–10 for component scope and provider, 14–46 for container props, saved contacts and name display, 47–66 for autocomplete and policy, 67–74 for phone collection and 76–97 for callbacks.

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-js-react-stripe-js-checkout-billing-address-element-2026-12-29|December 29, 2026 · BillingAddressElement]]

- [[raw/stripe-js-react-stripe-js-checkout-billing-address-element-2026-11-07|Previous November 7 capture for comparison]]

