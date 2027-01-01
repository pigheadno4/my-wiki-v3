---
title: "Stripe — Accept a payment with the Express Checkout Element (Android)"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment?platform=android"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-express-checkout-element-accept-a-payment-variant-446e168219-2026-12-29.md"
---

## December 29, 2026 · Accept a payment with the Express Checkout Element (Android)

The December 29, 2026 Android guide shows how the Express Checkout Element confirms a one-time Checkout Session when the customer completes an eligible Google Pay or Link wallet flow. The app needs no separate express Pay button or `presenter.confirm()` call.

- Developers need a Stripe account and Mobile Checkout Elements private-preview access. Migrate Payment Intents integrations to Checkout Sessions first. Explicitly set the server SDK to `2026-03-25.preview` or a later preview version. The examples use `2026-12-16.preview` and Stripe Android SDK `24.2.0`. Preview APIs and behavior can change (lines 17–21, 36–57, 95, 138–149).
- Create the Session on the server with `ui_mode` set to `mobile_elements` and at least one item. Only `one_time_price` is supported. A valid customer email is required before confirmation. The guide supplies a Customer with an email or sets `customer_email` and returns the Session client secret and publishable key to the app (lines 140–197).
- Use Jetpack Compose and opt in to `CheckoutSessionPreview`. Initialize `PaymentConfiguration` before configuring the controller, include the Express Checkout Element configuration and display the Element only after configuration succeeds. Android authentication needs no return URL. Google Pay separately requires enabling its API in `AndroidManifest.xml` (lines 60–114, 199–207, 288–332).
- Google Pay and Link display by default when eligible. Link is unavailable when shipping addresses are required or automatic tax uses the billing address. Requiring a billing address also disables the web-based Link fallback. After the initial Session load, check `availableExpressCheckoutPaymentMethods` and offer another payment path or explain an empty result (lines 116–134, 334, 404–408).
- Handle completed, canceled and failed results in the UI and clear each result after handling it. Verify Checkout Session webhook signatures on the server and fulfill only after payment succeeds. Test each enabled method with test keys on a supported device, including cancellation, errors and missing wallets. Keep real user data out of sandbox Link accounts (lines 336–385).

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-express-checkout-element-accept-a-payment-variant-446e168219-2026-12-29|Accept a payment with the Express Checkout Element (Android), December 29]] · December 29, 2026 lines 9–21 for wallet confirmation and migration, 34–114 for Android setup, 116–197 for eligibility and Session creation, 199–356 for controller configuration, display and fulfillment, 358–385 for testing, 387–455 for hiding methods, observing availability and tracking confirmation, and 458–662 for button customization.

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-express-checkout-element-accept-a-payment-variant-446e168219-2026-12-29|December 29, 2026 · Accept a payment with the Express Checkout Element (Android)]]

