---
title: "Stripe — Update the Customer's phone number"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/js/react_stripe_js/checkout/update_phone_number"
raw_files:
  - "stripe-js-react-stripe-js-checkout-update-phone-number-2026-12-29.md"
  - "stripe-js-react-stripe-js-checkout-update-phone-number-2026-11-07.md"
---

## December 29, 2026 · Update the Customer's phone number

React Stripe.js Checkout integrations use `updatePhoneNumber` to set the customer's phone number when collecting it outside an Address Element. The Checkout Session must have `phone_number_collection.enabled` set to `true`.

- If a number set through `updatePhoneNumber` remains in place and a mounted Address Element is collecting a phone number when the integration calls `confirm`, confirmation fails. Call `updatePhoneNumber(null)` before switching to the Address Element's value.
- For Express Checkout Element payments, the wallet supplies the phone number and Checkout ignores the method's value.

On November 7, 2026, the React reference documented the nullable string argument, the phone update and the Express Checkout wallet exception (lines 7–9). On December 29, 2026, it retained those rules and explicitly required Session phone collection, explained when to use the method outside an Address Element and documented the confirmation failure and recovery with `null` (lines 7–13). The edit clarifies integration requirements without establishing when runtime enforcement began.

Evidence — [[raw/stripe-js-react-stripe-js-checkout-update-phone-number-2026-12-29|Update the Customer's phone number, December 29]] · Update the Customer's phone number, lines 7–16

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-js-react-stripe-js-checkout-update-phone-number-2026-12-29|December 29, 2026 · Update the Customer's phone number]]

- [[raw/stripe-js-react-stripe-js-checkout-update-phone-number-2026-11-07|Previous November 7 capture for comparison]]

