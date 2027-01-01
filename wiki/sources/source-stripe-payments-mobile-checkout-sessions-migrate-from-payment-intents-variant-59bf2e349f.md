---
title: "Stripe — Migrate from Payment Intents to Checkout Sessions"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/migrate-from-payment-intents?platform=react-native"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-migrate-from-payment-intents-variant-59bf2e349f-2026-12-29.md"
---

## December 29, 2026 · Migrate from Payment Intents to Checkout Sessions

Stripe’s React Native migration guide moves one-time in-app payments from direct PaymentIntent creation to a shared Checkout Session managed through Mobile Checkout Elements. The December 29, 2026 capture describes a private preview that excludes subscriptions and setup for future payments.

- Request preview access by email and enable at least one payment method. Keep the existing Payment Intents flow for unsupported options. This migration path excludes ACSS pre-authorized debits. For `customer_balance` with dynamic payment methods, create the PaymentIntent on the server with a customer-configured Account or a Customer and return its client secret instead of creating a deferred intent on the client.
- Upgrade the server SDK to use the latest API version. Create a Session with `ui_mode=mobile_elements` and `items` containing only `one_time_price`. Omit `mode` with `items`. To retain supported parameters through `payment_intent_data`, use `mode=payment` and `line_items` instead of `items`.
- Return the Session’s `client_secret` to the React Native app. Replace PaymentSheet or Embedded Payment Element initialization with `useCheckoutElements`, display its Payment Element and render the Session’s totals. Set `shipping_address_collection.allowed_countries` when collecting shipping addresses.
- Supply a valid checkout email before confirmation. A server-provided `customer_email` or `Customer.email` is immutable in the client SDK. For editable email, omit both server-provided values, optionally prefill `defaults.email` and call `updateEmail` on changes.
- Disable Pay during updates, without a selected payment option or while a configured shipping address is missing. Call `checkout.confirm()` and show customers localized errors or a generic fallback. Verify webhook signatures, handle events idempotently and use the Session ID as the order reference. Check payment status before fulfillment.

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-migrate-from-payment-intents-variant-59bf2e349f-2026-12-29|Migrate from Payment Intents to Checkout Sessions, December 29]] · December 29, 2026, lines 5–36 for React Native preview scope and comparison, 38–44 for payment method restrictions, 46–71 and 118–135 for server migration and parameter combinations, 137–191 for initialization, 193–217 for email, 219–296 for payment UI, confirmation and errors, and 298–315 for webhook handling and fulfillment.

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-migrate-from-payment-intents-variant-59bf2e349f-2026-12-29|December 29, 2026 · Migrate from Payment Intents to Checkout Sessions]]

