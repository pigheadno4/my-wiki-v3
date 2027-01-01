---
title: "Stripe — Express Checkout Element"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-express-checkout-element-2026-12-29.md"
---

## December 29, 2026 · Express Checkout Element

Stripe’s mobile Express Checkout Element displays eligible wallet buttons for one-time payments through the Checkout Sessions API in private preview. When the customer completes a wallet flow, the Element confirms the Checkout Session and reports the payment result to the app.

- Request private-preview access by providing an email address. If your checkout uses Payment Intents, migrate to Checkout Sessions before adding the Element.
- Reuse an existing Payment Element’s Checkout Session and controller, or offer express payments alone without rendering a Payment Element or separate Pay button.
- Button eligibility depends on the customer’s device and wallet setup, your payment method settings and the Element configuration. iOS supports Apple Pay and Link. Android supports Google Pay and Link. React Native follows the underlying platform.
- Known contact details can help Link recognize returning customers. If the server supplies an email through `customer_email` or a `Customer` with an email, omit `defaults.email` and don’t call `updateEmail` for that Session. You can still set `defaults.phone`. To set the initial email in the app, omit both server email sources and set `defaults.email` before initializing or configuring the controller.

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-express-checkout-element-2026-12-29|Express Checkout Element, December 29]] · Lines 7–26 cover preview access, migration, integration options and confirmation. Payment methods, lines 43–55, lists wallet eligibility and platform SDKs. Speed up the checkout process, lines 57–65, explains email ownership and controller timing, with platform examples on lines 67–93.

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-express-checkout-element-2026-12-29|December 29, 2026 · Express Checkout Element]]

