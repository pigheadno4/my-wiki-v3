---
title: "Stripe — Metronome invoice and payment reference"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [stripe, stripe-usage-based-billing]
canonical_url: "https://docs.stripe.com/billing/metronome-invoice-payment-reference"
raw_files:
  - "stripe-billing-metronome-invoice-payment-reference-2026-12-29.md"
---

## December 29, 2026 · Metronome invoice and payment reference

Metronome computes invoices and tracks their Stripe payment status through webhooks. Stripe collects payments and manages retries, while invoice corrections require coordination across independent records.

- Metronome creates all Stripe line items before creating the invoice and checks totals within a rounding tolerance. Account settings determine whether the Stripe invoice stays in draft for review or finalizes automatically. Tax processing can delay finalization.
- Payment-gated commits release credits only when the Stripe invoice reaches `paid`. ACH has a 13-day payment window. Failed payment-gated auto-recharge causes Metronome to void the invoice and disable auto-recharge.
- Void invoices in Metronome, Stripe and any downstream systems to keep records aligned.

Evidence — [[raw/stripe-billing-metronome-invoice-payment-reference-2026-12-29|Metronome invoice and payment reference, December 29]] · Invoice lifecycle and Invoice attributes, lines 13–38. Payments, Payment-gated commits and Payment failures, lines 42–65. Post-invoice operations, lines 69–73.

## Related

[[stripe]] · [[stripe-usage-based-billing]]

## Raw Sources

- [[raw/stripe-billing-metronome-invoice-payment-reference-2026-12-29|December 29, 2026 · Metronome invoice and payment reference]]

