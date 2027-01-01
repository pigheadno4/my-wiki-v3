---
title: "Stripe — Integrate India e-mandates"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-invoicing]
canonical_url: "https://docs.stripe.com/invoicing/india-emandate-guide"
raw_files:
  - "stripe-invoicing-india-emandate-guide-2026-12-29.md"
---

## December 29, 2026 · Integrate India e-mandates

Stripe Invoicing documents an API-only integration for using India e-mandates to collect one-time invoice payments off-session. The cardholder authenticates the mandate during setup, and customers receive advance notice before the charge.

- While the customer is signed in, create a SetupIntent with the payment method ID and mandate details. Supply a start timestamp within one day of the request date. Collect payment details with the Payment Element and call `stripe.confirmSetup`. Follow `next_action` when the SetupIntent enters `requires_action`. Successful cardholder authentication through 3DS makes the SetupIntent `succeeded` and exposes the mandate on it.
- Set `payment_settings[default_mandate]` when creating or updating the invoice. Stripe recommends setting the corresponding `default_payment_method`. Alternatively, pass both top-level `mandate` and `payment_method` to Invoice Pay, or pass `mandate` when confirming the invoice’s PaymentIntent.
- The mandate must remain active and the charge must fit its original amount and frequency. Customers can modify or cancel the mandate after notification. The guide describes the card charge and transition to `paid` after 26 hours.
- The separate exception for non-Indian cards concerns subscription registration requests, where Stripe ignores the card mandate options.

Evidence — [[raw/stripe-invoicing-india-emandate-guide-2026-12-29|Integrate India e-mandates, December 29]] · Lines 11–13 cover API-only one-time payments and off-session scope. Lines 15–38, 55 and 87–112 cover mandate setup, authentication and the subscription-specific exception. Lines 114–128 cover invoice defaults and charge conditions. Lines 130–140 cover Invoice Pay. Lines 143–177 cover PaymentIntent confirmation. Lines 179–181 cover notification and the 26-hour wait.

## Related

[[stripe]] · [[stripe-invoicing]]

## Raw Sources

- [[raw/stripe-invoicing-india-emandate-guide-2026-12-29|December 29, 2026 · Integrate India e-mandates]]

