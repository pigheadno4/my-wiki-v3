---
title: "Stripe — Save payment details during a Touch 'n Go payment"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-payment-methods]
canonical_url: "https://docs.stripe.com/payments/touch-n-go/save-during-payment"
raw_files:
  - "stripe-payments-touch-n-go-save-during-payment-2026-12-29.md"
---

## December 29, 2026 · Save payment details during a Touch 'n Go payment

Stripe’s December 29, 2026 server-side guide covers saving Touch 'n Go details during an initial MYR payment for later off-session charges using Accounts v2 or Customers v1. Recurring access is separate from preview access, and subsequent off-session charges require an active multi-use mandate.

- With a restricted API key, grant write access to Checkout Sessions, PaymentIntents, SetupIntents and PaymentMethods, plus Mandates read access (`mandate_read`).
- Create and confirm the initial PaymentIntent with `setup_future_usage=off_session`, customer authorization in `mandate_data` and a `return_url`. The Accounts v2 examples use `customer_account` and `payment_method_types[]`. Customers v1 examples use `customer` and `allowed_payment_method_types[]`.
- Redirect the customer using `next_action.redirect_to_url.url`. Verify each incoming webhook’s signature and Stripe source IP. Wait for `payment_intent.succeeded`, expand `latest_charge` on the PaymentIntent and retrieve the Mandate identified by the Charge’s `payment_method_details.touch_n_go.mandate`. Check for `active` before charging off session.
- For a later off-session payment, create and confirm another PaymentIntent with the customer and saved PaymentMethod IDs, amount, currency and `off_session=true`. This payment does not require `return_url`.

Evidence — [[raw/stripe-payments-touch-n-go-save-during-payment-2026-12-29|Save payment details during a Touch 'n Go payment, December 29]] · December 29, 2026, lines 9–11 for access and saving during payment, 13–31 for account and key permissions, 33–79 for initial confirmation, Accounts v2 and Customers v1 examples, redirect and mandate verification, 81–113 for saved off-session charges, and 115–119 for test authentication outcomes.

## Related

[[stripe]] · [[stripe-payment-methods]]

## Raw Sources

- [[raw/stripe-payments-touch-n-go-save-during-payment-2026-12-29|December 29, 2026 · Save payment details during a Touch 'n Go payment]]

