---
title: "Stripe — Update the Customer's phone number"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/js/custom_checkout/update_phone_number"
raw_files:
  - "stripe-js-custom-checkout-update-phone-number-2026-12-29.md"
  - "stripe-js-custom-checkout-update-phone-number-2026-11-07.md"
---

## December 29, 2026 · Update the Customer's phone number

Stripe.js Checkout confirmation fails if a number set through `actions.updatePhoneNumber` and a mounted Address Element collecting a phone number both supply a value at confirmation. Call `actions.updatePhoneNumber(null)` before switching to the Address Element’s value.

Use `actions.updatePhoneNumber(phoneNumber)` to update the customer’s phone number when collecting it outside an Address Element. The Checkout Session must have `phone_number_collection.enabled` set to `true`. For Express Checkout Element payments, Checkout uses the wallet’s phone number and ignores the value set through this method.

November 7, 2026 (lines 7–9) documented a nullable phone number and the Express Checkout wallet exception. December 29, 2026 (lines 7–13) retains both and explicitly requires phone collection on the Session. It also explains when to use the method, why two phone sources cause confirmation to fail and how to clear the earlier value with `null`. The edit does not establish when runtime enforcement began.

Evidence — [[raw/stripe-js-custom-checkout-update-phone-number-2026-12-29|Update the Customer's phone number, December 29]] · Update the Customer's phone number, lines 7–16, especially lines 9–13.

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-js-custom-checkout-update-phone-number-2026-12-29|December 29, 2026 · Update the Customer's phone number]]

- [[raw/stripe-js-custom-checkout-update-phone-number-2026-11-07|Previous November 7 capture for comparison]]

