---
title: "Stripe Payment Request"
type: concept
category: technology
tags: [stripe, stripe-payment-request]
---

## Overview

Stripe.js `PaymentRequest` delivers a `PaymentResponse` payload to `token`, `paymentmethod` or `source` event handlers. See [[source-stripe-js-appendix-payment-response#December 29, 2026 · The PaymentResponse object|The PaymentResponse object]].

Stripe.js `PaymentRequest` emits `shippingaddresschange` and `shippingoptionchange` events that an integration handles by passing `UpdateDetails` to `updateWith`. See [[source-stripe-js-appendix-update-details#December 29, 2026 · The UpdateDetails object|The UpdateDetails object]].

## December 2026 documentation

- [[source-stripe-js-react-stripe-js-elements-other-payment-request-button-element#December 29, 2026 · PaymentRequestButtonElement|PaymentRequestButtonElement]] — React `PaymentRequestButtonElement` reference for Stripe.js `dahlia` or earlier with `@stripe/react-stripe-js` 6.x, covering callback arguments and migration to Express Checkout.

- [[source-stripe-js-appendix-update-details#December 29, 2026 · The UpdateDetails object|The UpdateDetails object]] — Stripe.js `UpdateDetails` appendix for responding to `PaymentRequest` shipping address and option changes with `updateWith`, including Apple Pay deferred payment fields.

- [[source-stripe-js-appendix-payment-response#December 29, 2026 · The PaymentResponse object|The PaymentResponse object]] — Stripe.js PaymentResponse appendix — call `complete(status)` when you have processed the token data to report the result to the browser. The call must occur within 30 seconds.
