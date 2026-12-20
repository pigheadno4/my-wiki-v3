---
title: "Stripe.js PaymentRequest UpdateDetails"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/js/appendix/update_details"
raw_files:
  - "stripe-js-appendix-update-details-2026-11-07.md"
tags: [stripe, stripe-js, payment-request, shipping, apple-pay]
---

## Overview

This dated [[stripe|Stripe]] appendix covers the `UpdateDetails` passed to `updateWith` after the lower-level `PaymentRequest` fires `shippingaddresschange` or `shippingoptionchange` (2026-11-07 raw lines 5–8). See the [[source-stripe-js#PaymentRequest and supporting browser APIs|Stripe.js browser PaymentRequest overview]] and [[stripe-express-checkout-element#Migrating from Payment Request Button Element|Express Checkout Element migration]] for the separate browser callbacks and historical Button transition. The [[stripe-elements#Stripe.js Loader Boundary|Elements loader and declaration history]] has its own version evidence.

## Browser status and updated amounts

- `success` allows the customer to proceed. `fail` prevents the attempted change. The browser can display the more specific `invalid_shipping_address` error only for the `shippingaddresschange` handler (2026-11-07 raw lines 10–19).
- A new `total` is a `PaymentItem`, when applicable. `displayItems` shows browser line items whose amounts need not add up to `total` (2026-11-07 raw lines 21–27).
- `shippingOptions` contains `ShippingOption` objects. The browser initially shows the first option as the default (2026-11-07 raw lines 29–31).

- [[raw/stripe-js-payment-request-events-on-shipping-address-change-2026-11-07]] — November 2026 raw reference — Shipping address change event.

- [[raw/stripe-js-payment-request-events-on-shipping-option-change-2026-11-07]] — November 2026 raw reference — Shipping option change event.

## Apple Pay fields

The optional `applePay` properties pass through to the Apple Pay API. The appendix lists recurring request details, including regular and trial billing, and automatic reload parameters, including the reload threshold. The linked Apple Pay references cover those Apple Pay request types (2026-11-07 raw lines 33–60).

## Raw Sources

- [[raw/stripe-js-appendix-update-details-2026-11-07|Stripe.js UpdateDetails appendix (2026-11-07)]]
