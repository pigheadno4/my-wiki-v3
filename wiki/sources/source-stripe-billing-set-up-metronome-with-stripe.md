---
title: "Stripe — Set up Metronome with Stripe"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [stripe, stripe-usage-based-billing]
canonical_url: "https://docs.stripe.com/billing/set-up-metronome-with-stripe"
raw_files:
  - "stripe-billing-set-up-metronome-with-stripe-2026-12-29.md"
---

## December 29, 2026 · Set up Metronome with Stripe

Metronome can bill for usage while Stripe collects payments. When Stripe Subscriptions handles recurring billing, configure Metronome to invoice usage for the same customers.

- Choose an integration pattern and billing architecture before setup. If you’ve already used a Stripe API key with Metronome, use **Sign in with Stripe** to access your existing account.
- Set up webhook listeners for both providers and verify incoming Stripe webhook signatures before processing events.
- For Stripe Subscriptions, add the Stripe customer ID to the Metronome customer, create a pricing contract, apply any credits or commits and send usage. Metronome automatically forwards non-zero invoices to Stripe at the end of the billing period.

Evidence — [[raw/stripe-billing-set-up-metronome-with-stripe-2026-12-29|Set up Metronome with Stripe, December 29]] · Before you begin and Setup checklist, lines 13–26. Configure Metronome with Stripe Subscriptions, lines 30–35.

## Related

[[stripe]] · [[stripe-usage-based-billing]]

## Raw Sources

- [[raw/stripe-billing-set-up-metronome-with-stripe-2026-12-29|December 29, 2026 · Set up Metronome with Stripe]]

