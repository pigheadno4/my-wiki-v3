---
title: "Stripe — AI Token Price Catalog for Metronome"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/token-billing/ai-prices"
raw_files:
  - "stripe-billing-token-billing-ai-prices-2026-11-07.md"
tags: [stripe, metronome, token-billing, pricing, usage-based-billing]
---

## Tracked model and provider prices

The November 7, 2026 [[stripe|Stripe]] capture describes the token-price catalog for [[metronome-token-billing|Metronome Token Billing]]. A publisher creates and owns a model. A provider serves inference and sets the rate used for billing. The same model can have different prices through different providers. Stripe says that any model listed in the catalog can be added when creating a Metronome token-billing rate card (raw lines 5–17).

## Token types and usage counts

Providers meter input and output separately and determine counts and corresponding rates. Cached input comes from cached prompt tokens. Cached output is a previously generated response served from cache. Some providers report cached output separately, while others include it in cached input. Reporting can also vary by model family. These descriptions concern provider usage and do not define the Metronome ingest schema (raw lines 19–26).

## Catalog update timing and web lookup

Stripe says tracked catalog prices update automatically when providers change published rates, with a possible delay. The [interactive table](https://docs.stripe.com/billing/token-billing/ai-prices.md#pricing-table-prices-per-1m-tokens) is in the web view, quotes prices per million tokens, and can be filtered by publisher, provider, token type, display name or price threshold. The plaintext capture contains no model rows or numeric prices (raw lines 28–36).

Catalog tracking does not specify when existing customer rates or invoices change. The [[source-stripe-billing-token-billing#Dated preview and price-sync statements|Stripe resale overview]] compares the November product statement with the August native setup guide's separately dated existing-rate update qualification.

## Related Pages

- [[source-stripe-billing-token-billing]] — Stripe overview of resale and own-app usage charging.
- [[metronome-token-billing#Pricing and provisioning]] — native managed rate-card setup and pricing.
- [[metronome-token-billing#Event and operational boundary]] — separate token-event schema and rating evidence.
- [[stripe-usage-based-billing]] — Stripe-native Billing Meters and Metronome routes.

- [[source-metronome-guides-pricing-packaging-billing-model-guides-token-billing]] — August native Metronome managed-rate-card and repricing guidance.

## Raw Sources

- [[raw/stripe-billing-token-billing-ai-prices-2026-11-07|Stripe — AI Token Price Catalog for Metronome, captured November 7, 2026]]
