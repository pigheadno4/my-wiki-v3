---
title: "Stripe — Migrate from Payment Intents to Checkout Sessions"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/migrate-from-payment-intents?platform=android"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-migrate-from-payment-intents-variant-446e168219-2026-12-29.md"
---

## December 29, 2026 · Migrate from Payment Intents to Checkout Sessions

Stripe’s Android private-preview guide explains how to migrate an in-app Payment Intents integration to Mobile Checkout Elements for one-time payments. The server creates a Checkout Session, and the Android app uses its controller to manage the shared order and payment state.

- Request preview access by email and enable at least one payment method. The preview excludes subscriptions and future payment setup. Keep the existing Payment Intents flow for unsupported options. ACSS pre-authorized debits are unsupported. For `customer_balance` with dynamic payment methods, create the PaymentIntent on the server with a customer-configured Account or a Customer and return its `client_secret` to the app. Client-side deferred intent creation cannot support this combination.
- Upgrade the server SDK to use the latest API version. Create a Session with `ui_mode=mobile_elements` and `items` containing only `one_time_price`, omitting `mode`. To retain supported payment parameters through `payment_intent_data`, use `mode=payment` and `line_items` instead of `items`. Set `shipping_address_collection.allowed_countries` when collecting a shipping address. Return the Session’s `client_secret` to the app. Confirmation generates a PaymentIntent.
- Keep `CheckoutElementsController` in a `ViewModel`, create one presenter during Activity `onCreate`, and display the Session’s totals without recalculating them. Supply a valid checkout email before confirmation or confirmation fails. An email supplied through `customer_email` or `Customer.email` cannot be overridden in the client SDK. For editable email, omit both server-provided email sources and use your own UI with `updateEmail`.
- Disable Pay during updates, without a selected payment option, or while a configured shipping address is missing. Call `presenter.confirm()` directly from the UI and handle results in the controller builder’s callback. Show `displayMessage` when configuration, a Session update or confirmation fails.
- Verify webhook signatures and process events idempotently using the Session ID as the order reference. On `checkout.session.completed`, confirm and fulfill the order only if `payment_status` is `paid`. Otherwise wait for `checkout.session.async_payment_succeeded` and check payment status before delivery. On delayed payment failure, ask for another payment method. After expiry, create a new Session when the customer retries.

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-migrate-from-payment-intents-variant-446e168219-2026-12-29|Migrate from Payment Intents to Checkout Sessions, December 29]] · December 29, 2026 Android capture, lines 7–36 for preview access and purchase scope, 38–44 for payment method restrictions, 46–71 and 118–135 for server migration and parameter exceptions, 137–197 for Android initialization, 199–244 for email, 246–262 for the Payment Element, 264–302 for presenter confirmation, callbacks and errors, and 304–321 for webhook handling and fulfillment.

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-migrate-from-payment-intents-variant-446e168219-2026-12-29|December 29, 2026 · Migrate from Payment Intents to Checkout Sessions]]

