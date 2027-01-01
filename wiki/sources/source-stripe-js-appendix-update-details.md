---
title: "Stripe.js PaymentRequest UpdateDetails"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/js/appendix/update_details"
raw_files:
  - "stripe-js-appendix-update-details-2026-12-29.md"
  - "stripe-js-appendix-update-details-2026-11-07.md"
tags: [stripe, stripe-js, payment-request, shipping, apple-pay]
---

## December 29, 2026 · The UpdateDetails object

Stripe.js integrations pass `UpdateDetails` to `updateWith` to let a customer proceed or prevent a shipping address or option change. The object can also update amounts and shipping options and pass payment request details to Apple Pay.

- Use `success` to let the customer proceed or `fail` to prevent the change. Only a `shippingaddresschange` handler can use `invalid_shipping_address`, which prevents the change with a more specific error. Displayed line items need not sum to `total`. The first shipping option appears as the default.
- For `applePay.deferredPaymentRequest`, setting `deferredBilling.amountType` to `final` displays the configured amount on the Apple Pay sheet. If you supply either `freeCancellationDate` or `freeCancellationDateTimeZone`, supply both. Use a tz database time zone.

On 2026-11-07, the Apple Pay fields covered recurring payments and automatic reloads (lines 33–60). On 2026-12-29, the appendix also documents deferred payments, the `final` amount display and the paired cancellation fields (lines 53–68). The time zone names are examples. The recurring and automatic reload descriptions were reworded without changing their listed fields (2026-11-07 lines 35–60, 2026-12-29 lines 35–52 and 69–76). Shipping events, status restrictions, amounts and the default shipping option stayed the same (both dates, lines 8–31).

Evidence — [[raw/stripe-js-appendix-update-details-2026-12-29|The UpdateDetails object, December 29]] · The UpdateDetails object, lines 8–19 for event handling and status, 21–31 for amounts and shipping options, 33–76 for Apple Pay, especially 53–68 for deferred payments.

Related — [[stripe]] · [[stripe-payment-request]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-js-appendix-update-details-2026-12-29|December 29, 2026 · The UpdateDetails object]]

- [[raw/stripe-js-appendix-update-details-2026-11-07|Stripe.js UpdateDetails appendix (2026-11-07)]]
