---
title: "Stripe.js PaymentRequest PaymentResponse"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/js/appendix/payment_response"
raw_files:
  - "stripe-js-appendix-payment-response-2026-12-29.md"
  - "stripe-js-appendix-payment-response-2026-11-07.md"
tags: [stripe, stripe-js, payment-request, express-checkout]
---

## December 29, 2026 · The PaymentResponse object

Stripe.js delivers a `PaymentResponse` to a `PaymentRequest` event handler. The `token`, `paymentmethod` and `source` listeners receive `token`, `paymentMethod` and `source`, respectively.

Call `complete(status)` when you have processed the token data. The call must occur within 30 seconds. The appendix does not specify when the clock starts. The function returns `void` and reports the result to the browser. `success` permits the browser to close the payment interface. With `fail`, it may reopen the interface or show a message and close. `invalid_payer_name`, `invalid_payer_phone`, `invalid_payer_email` and `invalid_shipping_address` work like `fail` but allow a more specific message.

- `payerName`, `payerEmail` and `payerPhone` each require an explicit request when creating the `PaymentRequest`.
- `shippingAddress` and `shippingOption` require `requestShipping` set to `true` at creation and at least one supplied `ShippingOption`. The recipient’s phone may differ from the payer’s. Apple platforms omit `sortingCode` and `dependentLocality`.

On 2026-11-07, the `paymentmethod` link ended in `on_payment_method.md` and the deadline sentence repeated “must” (lines 7, 24). On 2026-12-29, the link ended in `on_paymentmethod.md` and the duplicate word was removed (lines 7, 24). Both captures instruct the handler to call `complete` when it has processed the token data and separately require the call within 30 seconds (lines 21–24 in both). Browser responses, conditional fields and the `browserCard` example are unchanged (lines 26–83 in both).

Evidence — [[raw/stripe-js-appendix-payment-response-2026-12-29|The PaymentResponse object, December 29]] · The PaymentResponse object, lines 7–19 for listener payloads, 21–39 for `complete`, 41–79 for payer and shipping conditions and 81–83 for `walletName`.

Related — [[stripe]] · [[stripe-payment-request]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-js-appendix-payment-response-2026-12-29|December 29, 2026 · The PaymentResponse object]]

- [[raw/stripe-js-appendix-payment-response-2026-11-07|Stripe.js PaymentResponse appendix (2026-11-07)]]
