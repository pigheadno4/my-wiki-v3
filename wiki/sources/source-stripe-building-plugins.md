---
title: "Stripe — Deprecated Legacy Plugins"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/building-plugins"
raw_files:
  - "stripe-building-plugins-2026-11-07.md"
tags: [stripe, plugins, stripe-apps, connect, deprecation, api-versioning]
---

## Deprecation and credential migration

The November 7, 2026 [[stripe|Stripe]] legacy plugin guide describes the retired pattern in which an external integration used the user's secret API keys to call Stripe or handle events. Stripe says plugins can no longer request users' secret API keys. It identifies restricted API keys and OAuth 2.0 as [[stripe-apps|Stripe Apps]] authentication choices and sends existing plugin operators to its separate [Stripe Apps or Connect migration decision guide](https://docs.stripe.com/stripe-apps/plugins/decide-migration.md) (raw lines 5–21).

## Historical plugin identity and versioning

The guide describes backend `setAppInfo` and Stripe.js `registerAppInfo`. Name is required, partner ID is required only for verified partners, and version and URL are optional. Integrations outside official libraries use the documented User-Agent format (raw lines 41–86).

It recommends pinning request `Stripe-Version`. The Ruby fixture uses `2022-08-01` as an example pin. Its webhook advice refers to the user's account API version. The separate November [[source-stripe-api-versions#Request and event versions|API versioning guide]] says explicitly versioned endpoints receive events in their own pinned version. Verify endpoint and request version selection independently ([Versioning raw, lines 30–48](../../raw/stripe-api-versions-2026-11-07.md#L30-L48), plugin raw lines 88–103).

## Payment form safeguards

The historical guidance requires client-side tokenization of card details and routes browser forms to Elements or Checkout. Backend-only connectors should direct users to those surfaces for tokenization. For browser payment forms, check HTTPS and show a clear error if the connection is insecure. Device-dependent payment buttons and alternative methods are separate option routes (raw lines 109–163).

## Related Pages

- [[stripe-apps#Application Model]] — replacement platform and distinct API-access options.
- [[source-stripe-building-extensions]] — separate legacy Connect extension deprecation.
- [[source-stripe-api-versions]] — request and event version selection.
- [Migrate a plugin to Stripe Apps or Stripe Connect](https://docs.stripe.com/stripe-apps/plugins/decide-migration.md) — provider migration decision guide.

## Raw Sources

- [[raw/stripe-building-plugins-2026-11-07|Stripe — Deprecated Legacy Plugins, captured November 7, 2026]]
