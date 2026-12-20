---
title: "Stripe — Bill for LLM Tokens with Metronome"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/token-billing"
raw_files:
  - "stripe-billing-token-billing-2026-11-07.md"
tags: [stripe, metronome, token-billing, usage-based-billing, pricing]
---

## Resell LLM tokens

The November 7, 2026 [[stripe|Stripe]] overview describes two [[metronome|Metronome]] billing paths. Platforms and gateways resell access with their own markup. Apps can charge their own users for AI feature usage (raw lines 9–22).

For resale, Stripe describes token-based products, rates and markups in Metronome, optionally combined with recurring fees or credits. Metronome evaluates usage in real time and sends invoices to Stripe for payment. Send usage events directly to Metronome with customer, model, token type and count. The guide describes input, output and cached tokens where supported. It also discusses fixed allowances, prepaid credit packs and top-ups, and custom or hybrid rates (raw lines 24–49).

## Dated preview and price-sync statements

Under **Resell LLM tokens**, Stripe calls the flow public preview and available to users with a Metronome account. It says it syncs prices for OpenAI, Anthropic and Google models and applies new prices to all customers when providers change prices or release models (raw lines 18–32).

The separate August 28, 2026 [[source-metronome-guides-pricing-packaging-billing-model-guides-token-billing|native Metronome setup guide]] calls its managed workflow private preview, describes adding new models to rate cards at the default markup, and says repricing existing rates after provider changes is coming soon ([August access, lines 17–21](../../raw/metronome/guides/pricing-packaging/billing-model-guides/token-billing-2026-08-28.md#L17-L21), [August pricing, lines 254–258](../../raw/metronome/guides/pricing-packaging/billing-model-guides/token-billing-2026-08-28.md#L254-L258)). The dated statements leave actual account eligibility, which existing rates get updated, and when changes flow to contracts and invoices unresolved.

## Charge an app’s own users

The other path meters consumption such as tokens, API calls or compute time without resale. Stripe lists per-unit pricing, tiered usage prices, and subscriptions with allowances and metered overages (raw lines 51–61).

## Related Pages

- [[metronome-token-billing#Pricing and provisioning]] — native managed rate-card and event guidance.
- [[source-metronome-guides-pricing-packaging-billing-model-guides-token-billing]] — dated native setup and ingest workflow.
- [[stripe-usage-based-billing]] — separate Stripe Billing Meters path and Metronome routes.
- [[source-stripe-billing-how-metronome-works-with-stripe]] — billing and collection responsibilities.

- [[source-stripe-billing-token-billing-ai-prices]] — Tokens and pricing.

## Raw Sources

- [[raw/stripe-billing-token-billing-2026-11-07|Stripe — Bill for LLM Tokens with Metronome, captured November 7, 2026]]
