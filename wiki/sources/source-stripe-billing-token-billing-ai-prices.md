---
title: "Stripe — AI Token Price Catalog for Metronome"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/token-billing/ai-prices"
raw_files:
  - "stripe-billing-token-billing-ai-prices-2026-12-29.md"
  - "stripe-billing-token-billing-ai-prices-2026-11-07.md"
tags: [stripe, metronome, token-billing, pricing, usage-based-billing]
---

## December 29, 2026 · Tokens and pricing

You can add any model in Stripe’s catalog when creating a Metronome token billing rate card. Use `author/model` in API requests and check the serving provider’s rate, which can differ for the same model.

- The author creates and owns the model. The provider serves requests and determines token counts and rates by type. Cached input measures prompt tokens read from cache. Some providers charge more than standard input for writing prompt tokens to cache.
- With the Metronome token billing integration, Stripe automatically updates tracked prices when providers change published rates. Updates can lag. The web table quotes prices per 1M tokens. The export contains no price rows and still calls the author filter “publisher.”

On November 7, 2026, Stripe called the model owner the publisher and described cached output as reported separately or included in cached input (lines 13–17, 23–26). On December 29, 2026, Stripe calls the owner the author, specifies `author/model` for API requests and describes cached writes and their possible premium in place of cached output (lines 13–17, 23–26). Both captures retain the same rate-card selection and automatic catalog update guidance, including possible delay (lines 9–11, 28–30).

Evidence — [[raw/stripe-billing-token-billing-ai-prices-2026-12-29|Tokens and pricing, December 29]] · December 29, 2026, lines 9–17 for model selection and API identifiers, 19–30 for token types and update timing, and 32–36 for the web pricing table.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-billing-token-billing-ai-prices-2026-12-29|December 29, 2026 · Tokens and pricing]]

- [[raw/stripe-billing-token-billing-ai-prices-2026-11-07|Stripe — AI Token Price Catalog for Metronome, captured November 7, 2026]]
