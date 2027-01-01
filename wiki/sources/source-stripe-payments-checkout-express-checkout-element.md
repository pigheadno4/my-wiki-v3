---
title: "Stripe — Accept a payment with the Express Checkout Element"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-express-checkout-element]
canonical_url: "https://docs.stripe.com/payments/checkout/express-checkout-element"
raw_files:
  - "stripe-payments-checkout-express-checkout-element-2026-12-29.md"
---

## December 29, 2026 · Accept a payment with the Express Checkout Element

Web developers can accept one-click payments with the Express Checkout Element by creating a Checkout Session on the server with `ui_mode` set to `elements`. The Session supplies the client secret and determines the line items, total and available payment methods.

- Serve checkout over HTTPS in development and production, register the domain in sandbox and live mode, and set `allow="payment *"` on any enclosing iframe. Load Stripe.js directly from `js.stripe.com` without bundling or self-hosting it. Apple Pay and PayPal require additional setup (lines 12, 33–37, 102–107, 177, 382).
- Stripe uses Dashboard payment method settings by default. On the Session, use `allowed_payment_method_types` to limit the list or `excluded_payment_method_types` to remove specific types. `card` enables Apple Pay and Google Pay. Explicit Link configuration requires both `link` and `card`. The introduction includes Klarna, but the Session mapping table gives no Klarna type (lines 10–16, 59–73).
- In HTML and JavaScript, initialize `stripe.initCheckoutElementsSdk` with the Session client secret, create and mount the Element, then handle `confirm` after `checkout.loadActions()` succeeds. Pass the event as `expressCheckoutConfirmEvent` to `actions.confirm`. In React, use `CheckoutElementsProvider` and `useCheckoutElements()` and call `checkoutState.checkout.confirm` in the success state. These calls initiate confirmation (lines 119–175, 192–278).
- Buttons can take time to appear and depend on country, device and browser. Optionally inspect `paymentMethods` on `availablepaymentmethodschange` to see which buttons display. To change merchant country, unmount the Element, change the publishable key and remount it (lines 12–22, 280–331).
- Test each method before going live. Keep real user data out of sandbox Link accounts. India-based Stripe accounts lack Google Pay support. For accounts outside India, users with Indian IP addresses can test Google Pay only in a sandbox. Apple Pay never displays for Indian IP addresses. Use test API keys with an active wallet card for Apple Pay or Google Pay. PayPal sandbox testing requires a sandbox account (lines 380–423).
- Connect platforms include the connected account when creating the Session on the server, as shown with the `Stripe-Account` header, and register every display domain. Disclose Stripe’s collection of customer interaction data and obtain the necessary rights and consents (lines 443–464).

Evidence — [[raw/stripe-payments-checkout-express-checkout-element-2026-12-29|Accept a payment with the Express Checkout Element, December 29]] · Lines 7–37 cover button eligibility and prerequisites, 59–96 cover method selection and Session creation, 98–278 cover Stripe.js and React setup and confirmation, 280–378 cover button visibility and styling, 380–441 cover testing, and 443–464 cover Connect and disclosure.

## Related

[[stripe]] · [[stripe-express-checkout-element]]

## Raw Sources

- [[raw/stripe-payments-checkout-express-checkout-element-2026-12-29|December 29, 2026 · Accept a payment with the Express Checkout Element]]

