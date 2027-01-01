---
title: "Stripe — Redirect-based payment methods"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-custom-payment-methods]
canonical_url: "https://docs.stripe.com/payments/payment-methods/custom-payment-methods/redirect"
raw_files:
  - "stripe-payments-payment-methods-custom-payment-methods-redirect-2026-12-29.md"
---

## December 29, 2026 · Redirect-based payment methods

Stripe Checkout’s redirect-based custom payment method preview requires the Checkout Sessions API. You build and host an adapter that starts the payment with your provider, returns a redirect URL and reports the result to Stripe.

Enter your email address to request preview access. When a customer pays, Stripe calls your adapter and redirects the customer to the URL it returns. Your provider processes the payment. PayPal is one example.

Evidence — [[raw/stripe-payments-payment-methods-custom-payment-methods-redirect-2026-12-29|Redirect-based payment methods, December 29]] · Lines 7–11 cover the Checkout Sessions API requirement, provider processing and adapter responsibilities. Lines 13–23 cover the preview access request.

## Related

[[stripe]] · [[stripe-custom-payment-methods]]

## Raw Sources

- [[raw/stripe-payments-payment-methods-custom-payment-methods-redirect-2026-12-29|December 29, 2026 · Redirect-based payment methods]]

