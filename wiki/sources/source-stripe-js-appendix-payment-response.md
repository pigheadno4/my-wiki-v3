---
title: "Stripe.js PaymentRequest PaymentResponse"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/js/appendix/payment_response"
raw_files:
  - "stripe-js-appendix-payment-response-2026-11-07.md"
tags: [stripe, stripe-js, payment-request, express-checkout]
---

## Overview

This dated [[stripe|Stripe]] browser appendix covers the `PaymentResponse` sent to a lower-level Stripe.js `PaymentRequest` listener. For the older Button Element and Express Checkout migration, see [[stripe-express-checkout-element#Migrating from Payment Request Button Element|Express Checkout Element migration]] and the [[source-stripe-legacy-apis#Integration Upgrade Map|historical integration upgrade map]]. The appendix describes the response and its browser callback. The linked migration material tracks Button and wrapper availability.

## Event payload and browser completion

The named listener determines the payment data property. `token` supplies `token`, `paymentmethod` supplies `paymentMethod`, and `source` supplies `source` (2026-11-07 raw lines 5–19).

After processing the event's data, call `complete(status)` within 30 seconds. `success` tells the browser the interface can close. With `fail`, the browser can re-show the interface or display a message and close. `invalid_payer_name`, `invalid_payer_phone`, `invalid_payer_email`, and `invalid_shipping_address` are failure outcomes that let the browser show a more specific error (2026-11-07 raw lines 21–39). Treat completion as a report to the browser UI. Payment state and fulfillment require their own evidence.

- [[raw/stripe-js-payment-request-events-on-paymentmethod-2026-11-07]] — November 2026 raw reference — PaymentMethod event.

- [[raw/stripe-js-payment-request-events-on-source-2026-11-07]] — November 2026 raw reference — Source event.

- [[raw/stripe-js-payment-request-events-on-token-2026-11-07]] — November 2026 raw reference — Token event.

## Conditional customer and shipping fields

- `payerName`, `payerEmail`, and `payerPhone` appear when their individual options were explicitly requested when creating the PaymentRequest (2026-11-07 raw lines 41–51).
- Final `shippingAddress` and `shippingOption` require `requestShipping: true` and at least one supplied shipping option. The shipping recipient's phone can differ from the requested payer phone. The address omits `sortingCode` and `dependentLocality` on Apple platforms (2026-11-07 raw lines 53–79).
- `walletName` identifies the customer's selected wallet. The capture gives `browserCard` as an example (2026-11-07 raw lines 81–83).

## Raw Sources

- [[raw/stripe-js-appendix-payment-response-2026-11-07|Stripe.js PaymentResponse appendix (2026-11-07)]]
