---
title: "Stripe — Create a Billing Address Element"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/js/custom_checkout/create_billing_address_element"
raw_files:
  - "stripe-js-custom-checkout-create-billing-address-element-2026-12-29.md"
  - "stripe-js-custom-checkout-create-billing-address-element-2026-11-07.md"
---

## December 29, 2026 · Create a Billing Address Element

Stripe.js developers can use `checkout.createBillingAddressElement(options?: object)` to create a Billing Address Element. The phone field is hidden by default and becomes required when displayed.

- Set `fields.phone` to `always` only with `phone_number_collection.enabled` set to `true` on the Checkout Session. Both the default `auto` and `never` hide the field. Omit `validation.phone.required` when creating or updating the Element.
- Only one Address Element can collect a phone number at a time. While it is mounted and collecting the number, Checkout uses its value automatically. Do not also call `updatePhoneNumber` or pass `phoneNumber` to `confirm`.
- The first saved contact is selected automatically. `display.name` defaults to a full name field and supports `split` or `organization`.
- Autocomplete defaults to `automatic`. In certain countries, Stripe supplies a Google Maps key when the Payment Element is mounted in the same Elements group in a single-page application or the Address Element is used in an active Link session. Use `disabled` to turn autocomplete off. Only `google_maps_api` mode needs your own `apiKey`, which is used only when Stripe’s key is unavailable.
- Using autocomplete entails compliance with the Google Maps Platform Acceptable Use Policy. Stripe may disable autocomplete or take other action for violations.

On November 7, 2026, the reference listed a saved contact’s `phone` and ended the initialization options after autocomplete, without documenting `fields.phone` (lines 29–30 and 53–58). On December 29, 2026, it added the hidden default, Session prerequisite, required displayed field and restrictions on combining phone sources (lines 57–64). The optional factory argument, name display and autocomplete rules remained unchanged (both dates, lines 7–12 and 31–56). The edit does not establish a rollout date or SDK version.

Evidence — [[raw/stripe-js-custom-checkout-create-billing-address-element-2026-12-29|Create a Billing Address Element, December 29]] · December 29, 2026, lines 7–14 and 29–36 for creation, contacts and name display, 37–56 for autocomplete and Google Maps terms, and 57–64 for phone collection.

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-js-custom-checkout-create-billing-address-element-2026-12-29|December 29, 2026 · Create a Billing Address Element]]

- [[raw/stripe-js-custom-checkout-create-billing-address-element-2026-11-07|Previous November 7 capture for comparison]]

