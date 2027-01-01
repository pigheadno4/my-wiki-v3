---
title: "Stripe — Jaywan"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-payment-methods]
canonical_url: "https://docs.stripe.com/payments/jaywan"
raw_files:
  - "stripe-payments-jaywan-2026-12-29.md"
---

## December 29, 2026 · Jaywan

Stripe’s December 29, 2026 guide describes a private preview for selected UAE businesses to accept online Jaywan debit and prepaid card payments from UAE customers in AED. Businesses whose accounts Stripe enables can use their existing card payment integration without adding a separate integration.

- Stripe was rolling out access gradually and was not accepting preview access requests. Direct eligibility questions to your Stripe account team.
- Inspect the Charge’s `payment_method_details.card.network` field. A value of `jaywan` identifies a payment processed over the Jaywan network.
- The preview excludes Stripe Terminal and all other card-present payments. It supports recurring payments, manual capture, refunds and partial refunds, but excludes multicapture. Standard payout timing applies.

Evidence — [[raw/stripe-payments-jaywan-2026-12-29|Jaywan, December 29]] · December 29, 2026, lines 7–9 for network and online scope, 11–51 for payment method properties, 53–66 for account location and product support, 68–76 for preview access and integration, 78–80 for network identification and 82–86 for card-present exclusions.

## Related

[[stripe]] · [[stripe-payment-methods]]

## Raw Sources

- [[raw/stripe-payments-jaywan-2026-12-29|December 29, 2026 · Jaywan]]

