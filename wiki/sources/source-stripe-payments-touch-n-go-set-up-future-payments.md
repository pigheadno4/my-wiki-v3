---
title: "Stripe — Set up future Touch 'n Go payments"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-payment-methods]
canonical_url: "https://docs.stripe.com/payments/touch-n-go/set-up-future-payments"
raw_files:
  - "stripe-payments-touch-n-go-set-up-future-payments-2026-12-29.md"
---

## December 29, 2026 · Set up future Touch 'n Go payments

Stripe’s December 29, 2026 server-side guide explains how to save Touch 'n Go details with a SetupIntent and determine the payment amount or date later. Recurring access is separate from preview access, and an off-session charge requires an active mandate.

- Request recurring access from Stripe. Without it, requests using `setup_future_usage` or a SetupIntent return an error. Restricted API keys need write access to Checkout Sessions, PaymentIntents, SetupIntents and PaymentMethods, plus `mandate_read` for Mandates.
- Create a `touch_n_go` PaymentMethod and confirm a SetupIntent with its ID, the customer’s ID, `usage=off_session`, `mandate_data` recording authorization and a `return_url`. Touch 'n Go excludes `on_session` and single-use SetupIntents. The Accounts v2 examples use `customer_account` and `payment_method_types` while Customers v1 examples use `customer` and `allowed_payment_method_types`.
- When the SetupIntent returns `requires_action`, redirect the customer to `next_action.redirect_to_url.url`. Verify each webhook’s signature and Stripe source IP. Wait for `setup_intent.succeeded`, then retrieve the Mandate using the SetupIntent’s `mandate` ID and check for `active`.
- To attempt the later charge, create and confirm a PaymentIntent with the customer and PaymentMethod IDs, amount, currency and `off_session=true`. This payment needs no `return_url`. The Charge records the mandate ID in `payment_method_details.touch_n_go.mandate`.

Evidence — [[raw/stripe-payments-touch-n-go-set-up-future-payments-2026-12-29|Set up future Touch 'n Go payments, December 29]] · December 29, 2026 capture, lines 7–13 for access and setup options, 15–33 for account and key permissions, 35–87 for server-side setup, Accounts v2 and Customers v1 examples, redirect and mandate checks, 89–121 for the later charge and 123–127 for test authorization and refusal.

## Related

[[stripe]] · [[stripe-payment-methods]]

## Raw Sources

- [[raw/stripe-payments-touch-n-go-set-up-future-payments-2026-12-29|December 29, 2026 · Set up future Touch 'n Go payments]]

