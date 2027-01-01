---
title: "Stripe — TrueMoney payments"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-payment-methods]
canonical_url: "https://docs.stripe.com/payments/truemoney"
raw_files:
  - "stripe-payments-truemoney-2026-12-29.md"
---

## December 29, 2026 · TrueMoney payments

Stripe’s December 29, 2026 guide describes TrueMoney wallet payments in Thai baht for Thai customers of businesses with US Stripe accounts. Customers approve payments on TrueMoney, while recurring charges require separate preview access and a customer-authorized mandate.

- Join the TrueMoney waitlist by email. Stripe reviews applications and contacts eligible applicants. Manual capture is unsupported.
- Businesses must have recurring payments preview access before saving or reusing TrueMoney or using Subscriptions or Invoicing. They can request access through their Stripe representative. Only `off_session` is supported for `setup_future_usage` and SetupIntent `usage`. A customer-authorized saved mandate permits subsequent off-session charges without a redirect.
- One-time and recurring payments each have a documented range of 20–50,000 THB. Custom account limits and settlement-currency minimums can alter the bounds.
- Customers cannot dispute payments or file chargebacks. Encourage them to contact you directly. Full and partial refunds are asynchronous and normally available for 365 days after the original payment, subject to the account’s refund window.
- For accounts with preview access, `payment_method_details.truemoney` on the Charge includes the mandate ID and a wallet fingerprint. Use the fingerprint to check whether two payments used the same TrueMoney account. Never use it as proof of customer identity.

Evidence — [[raw/stripe-payments-truemoney-2026-12-29|TrueMoney payments, December 29]] · December 29, 2026, lines 5–11 and 13–70 for eligibility, wallet properties and product support, 72–82 for the waitlist, 84–96 for checkout and integration guidance, 98–104 for recurring mandates and usage settings, 106–111 for transaction limits, 113–121 for refunds and disputes, and 123–130 for preview Charge details.

## Related

[[stripe]] · [[stripe-payment-methods]]

## Raw Sources

- [[raw/stripe-payments-truemoney-2026-12-29|December 29, 2026 · TrueMoney payments]]

