---
title: "Stripe — Migrate from Payment Intents to Checkout Sessions"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/migrate-from-payment-intents?platform=ios"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-migrate-from-payment-intents-variant-32408288dc-2026-12-29.md"
---

## December 29, 2026 · Migrate from Payment Intents to Checkout Sessions

Stripe’s December 29, 2026 iOS guide covers migrating an in-app Payment Intents integration to Mobile Checkout Elements for one-time payments in private preview. The server creates a Checkout Session, and the app uses `CheckoutElementsController` to manage checkout and confirm payment against that shared Session.

- Request preview access by email and enable at least one payment method. Keep the existing Payment Intents flow for unsupported options. The preview excludes subscriptions and future payment setup. This integration path excludes ACSS pre-authorized debits.
- For a client-created deferred intent, dynamic payment methods cannot use `customer_balance`. To use it, create a PaymentIntent on the server with a customer-configured Account or a Customer and return its `client_secret` to the app.
- Upgrade the server SDK to use the latest API version. Create a Session with `ui_mode=mobile_elements` and `items` using only `one_time_price`. Omit `mode` with `items`. To retain supported payment parameters through `payment_intent_data`, use `mode=payment` and `line_items` instead. Return the Session’s `client_secret` to the app. Confirmation generates a PaymentIntent.
- Use the `CheckoutSessionPreview` import and initialize `CheckoutElementsController`. Display its Payment Element and Session totals. Set `shipping_address_collection.allowed_countries` when collecting shipping addresses. Disable Pay during updates, without a selected payment option or while a required shipping address is missing.
- Provide a valid checkout email before confirmation. An email supplied through `customer_email` or `Customer.email` cannot be overridden in the client SDK. For editable email, omit both server email sources, optionally prefill `defaults.email` before initialization and call `updateEmail` on changes. Display initialization, update and confirmation errors to the customer.
- Verify webhook signatures and make fulfillment idempotent using the Session ID as the order reference. Check payment status before delivery. Handle delayed success, failure and expiration on the server.

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-migrate-from-payment-intents-variant-32408288dc-2026-12-29|Migrate from Payment Intents to Checkout Sessions, December 29]] · December 29, 2026 iOS capture, lines 9–36 for preview access and purchase scope, 38–44 for payment method restrictions, 46–71 and 118–135 for server migration and parameter alternatives, 137–229 for controller initialization, 231–253 for email, 255–381 for payment UI and confirmation, 383–406 for errors and fulfillment events.

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-migrate-from-payment-intents-variant-32408288dc-2026-12-29|December 29, 2026 · Migrate from Payment Intents to Checkout Sessions]]

