---
title: "Stripe — GCash payments"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-payment-methods]
canonical_url: "https://docs.stripe.com/payments/gcash"
raw_files:
  - "stripe-payments-gcash-2026-12-29.md"
---

## December 29, 2026 · GCash payments

Stripe’s December 29, 2026 guide describes a preview for US B2B and B2C businesses accepting one-time GCash wallet payments from customers in the Philippines. Customers have five minutes to authenticate and confirm in the GCash app. Payment confirmation is immediate and settlement follows the standard payout schedule.

- Businesses join the waitlist by email. Stripe reviews applications and contacts eligible applicants. The guide lists immediate activation subject to review. Cross-border payments are supported for amounts from PHP 50 to PHP 100,000.
- Stripe recommends full-page Checkout and the Checkout Sessions API. Payment Links, embedded forms, Payment Element, Payment Intents and Connect are also supported. GCash is single-use and excludes recurring payments, manual capture, Setup Intents and Payment Intents with `setup_future_usage`.
- Full and partial refunds are asynchronous, cannot be canceled and must be submitted within 365 days of payment. GCash returns funds to the original funding source. If a refund fails, Stripe restores the amount to your Stripe balance and you must refund the customer another way.
- GCash does not support chargebacks or withdraw funds from your Stripe balance over disputes. GCash may direct customers back to you for a full or partial refund.
- For Connect destination charges, Stripe uses the connected account’s statement descriptor and business name when `on_behalf_of` is set. Otherwise it uses the platform’s.

Evidence — [[raw/stripe-payments-gcash-2026-12-29|GCash payments, December 29]] · December 29, 2026, lines 9–19 for wallet use, timing and preview enrollment, 29–48 for eligibility and transaction limits, 49–73 for capabilities, 74–88 for refund submission and final status, 90–94 for disputes, 96–122 for product and API support, 123–139 for customer authorization, 141–149 for statement descriptors and 151–155 for activation and the separate manual integration guide.

## Related

[[stripe]] · [[stripe-payment-methods]]

## Raw Sources

- [[raw/stripe-payments-gcash-2026-12-29|December 29, 2026 · GCash payments]]

