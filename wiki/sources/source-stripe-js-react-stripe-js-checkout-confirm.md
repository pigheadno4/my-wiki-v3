---
title: "Stripe — Confirm the Checkout Session"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/js/react_stripe_js/checkout/confirm"
raw_files:
  - "stripe-js-react-stripe-js-checkout-confirm-2026-12-29.md"
  - "stripe-js-react-stripe-js-checkout-confirm-2026-11-07.md"
---

## December 29, 2026 · Confirm the Checkout Session

When confirming a Checkout Session in React Stripe.js, pass `phoneNumber` only if the Session has `phone_number_collection.enabled` set to `true` and no mounted Address Element collects a phone number. If a mounted Address Element collects it, omit `phoneNumber` because Checkout uses the Element’s value automatically.

- Before calling `confirm(options?: object)`, read and display either `total.total.amount` or all three of `total.total.minorUnitsAmount`, `currency` and `minorUnitsAmountDivisor` from the checkout object. Omitting this step causes an error.
- Supply `returnUrl` if Session creation omitted `return_url`. Successful confirmation redirects by default. With `redirect: "if_required"`, only redirect-based payment methods trigger a redirect.
- A supplied `paymentMethod` ID replaces the Payment Element’s selection for the confirmation attempt. `savePaymentMethod` indicates whether the customer consented to saving the method.
- Use `expressCheckoutConfirmEvent` for the Express Checkout Element’s `confirm` event and `formConfirmEvent` for the Embedded form’s `confirm` event.

On November 7, 2026, the React Stripe.js reference said a supplied `phoneNumber` overrides any value previously set through `updatePhoneNumber` (lines 31–34). On December 29, 2026, it requires `phone_number_collection.enabled` to be `true` and limits that override to cases where no mounted Address Element collects a phone number. Otherwise, omit the option and let Checkout use the Element’s value automatically (lines 31–36). Both captures retain the amount-display requirement and redirect rules (lines 11, 15–16 and 25–26). The edit does not identify a package version or establish when runtime enforcement began.

Evidence — [[raw/stripe-js-react-stripe-js-checkout-confirm-2026-12-29|Confirm the Checkout Session, December 29]] · December 29, 2026, lines 7–11 for confirmation and required amount display, 15–26 for return URLs, payment methods and redirects, 27–36 for email and phone overrides, 37–76 for billing and shipping addresses, and 77–80 for component confirmation events.

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-js-react-stripe-js-checkout-confirm-2026-12-29|December 29, 2026 · Confirm the Checkout Session]]

- [[raw/stripe-js-react-stripe-js-checkout-confirm-2026-11-07|Previous November 7 capture for comparison]]

