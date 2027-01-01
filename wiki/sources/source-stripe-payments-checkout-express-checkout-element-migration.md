---
title: "Stripe — Migrate to the Express Checkout Element with Checkout Sessions"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-express-checkout-element]
canonical_url: "https://docs.stripe.com/payments/checkout/express-checkout-element/migration"
raw_files:
  - "stripe-payments-checkout-express-checkout-element-migration-2026-12-29.md"
---

## December 29, 2026 · Migrate to the Express Checkout Element with Checkout Sessions

Stripe’s guide covers migrating an existing Payment Request Button Element integration to the Express Checkout Element with Checkout Sessions. The integration moves order configuration to the server and can display multiple eligible payment buttons, including PayPal, Amazon Pay and Klarna alongside Apple Pay, Google Pay and Link.

- If you use Charges with tokens, migrate to Checkout Sessions first. If you want to keep Payment Intents, follow the separate Payment Intents migration guide. Enable at least one payment method in the Dashboard. Stripe enables cards and other common methods by default.
- Create the Checkout Session on the server with `ui_mode: 'elements'`. Configure line items, currency, requested customer details and shipping there. The Element collects email directly from the wallet without additional configuration.
- Initialize Checkout with the Session’s `client_secret` and mount the Express Checkout Element. Replace the pre-mount `canMakePayment()` check with the `ready` event and inspect `availablePaymentMethods` if the surrounding UI depends on availability.
- To save payment details for future use, set `payment_intent_data.setup_future_usage` and supply an existing Customer or configure `customer_creation`. Stripe saves the method to the Customer after successful payment. Choose `off_session` for future charges without the customer present or `on_session` when they will be present.
- Pass the Element’s `confirm` event as `expressCheckoutConfirmEvent` to Checkout. Show confirmation errors to the customer. Checkout handles required authentication and redirects. Use server-side Checkout Session webhooks for fulfillment and handle asynchronous success and failure for delayed methods.

Evidence — [[raw/stripe-payments-checkout-express-checkout-element-migration-2026-12-29|Migrate to the Express Checkout Element with Checkout Sessions, December 29]] · December 29, 2026 capture, lines 5–17 for migration paths and payment method settings, 19–53 for server configuration and field mapping, 55–248 for HTML and JavaScript and React initialization and mounting, 250–301 for saving payment details, 303–431 for styling, 433–567 for availability, 569–686 for confirmation and error handling, and 688–690 for fulfillment webhooks.

## Related

[[stripe]] · [[stripe-express-checkout-element]]

## Raw Sources

- [[raw/stripe-payments-checkout-express-checkout-element-migration-2026-12-29|December 29, 2026 · Migrate to the Express Checkout Element with Checkout Sessions]]

