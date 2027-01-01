---
title: "Stripe — Accept a payment with the Express Checkout Element (React Native)"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment?platform=react-native"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-express-checkout-element-accept-a-payment-variant-59bf2e349f-2026-12-29.md"
---

## December 29, 2026 · Accept a payment with the Express Checkout Element (React Native)

The December 29, 2026 React Native guide shows how to accept one-time payments through eligible Apple Pay, Google Pay and Link buttons. The Express Checkout Element confirms the Checkout Session when the customer completes the wallet flow, so the app handles `onResult` without a separate express Pay button or `checkout.confirm()` call.

- Developers need a Stripe account and Mobile Checkout Elements private-preview access. Migrate Payment Intents integrations to Checkout Sessions first. Explicitly set the server SDK to `2026-03-25.preview` or a later preview version. The example uses `2026-12-16.preview`. Private-preview SDK names and behavior can change (lines 17–21, 36–46, 105–112, 223–233).
- At checkout, the server creates a Session with `ui_mode` set to `mobile_elements` and at least one item. Only `one_time_price` is supported. A valid customer email is required before confirmation. The guide supplies it through a Customer with an email or `customer_email`. The app loads the Session with the returned client secret (lines 225–228, 266–282).
- Return `expressCheckoutElement` with `onResult` from the `getConfiguration` function passed to `useCheckoutElements`. Render `ExpressCheckoutElementView` when the hook supplies the Element. Show localized loading or configuration errors from `checkout.error` with a generic fallback. Keep diagnostic `message` values out of customer-facing text (lines 284–352, 377–406).
- Configure Apple Pay on iOS and set `merchantIdentifier` on the existing `StripeProvider`. Apple Pay cannot be hidden independently in Express Checkout while retained in the Payment Element. Enable Google Pay in the Android manifest before offering it. Google Pay on Android and Link appear by default when eligible. Methods requiring a return URL cannot appear without one. Register a custom scheme and forward incoming URLs to Stripe. Universal links are unsupported (lines 114–167, 354–375, 473–490).
- Link is unavailable when the Session requires a shipping address or calculates automatic tax from the billing address. Requiring a billing address also rules out the web-based Link fallback. After loading, if no method qualifies, offer another payment path or explain the absence of express payments (lines 135–157, 379, 490).
- Keep the Payment Element’s Pay button and handle its `checkout.confirm()` result separately if both Elements appear. Verify webhook signatures on the server and fulfill only after payment succeeds. Test receipt of `checkout.session.completed`. Clear local Link authentication state on logout if the app supports customer accounts. Keep real user data out of sandbox Link accounts (lines 408–438, 454, 467–471).

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-express-checkout-element-accept-a-payment-variant-59bf2e349f-2026-12-29|Accept a payment with the Express Checkout Element (React Native), December 29]] · December 29, 2026, React Native, lines 9–21 and 34–131 for prerequisites and SDK setup, 133–219 for eligibility and return URLs, 221–282 for Session creation, 284–406 for configuration and rendering, 408–438 for confirmation and fulfillment, 440–471 for wallet tests, and 473–710 for visibility, availability and button customization.

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-express-checkout-element-accept-a-payment-variant-59bf2e349f-2026-12-29|December 29, 2026 · Accept a payment with the Express Checkout Element (React Native)]]

