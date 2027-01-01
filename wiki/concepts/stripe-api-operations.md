---
title: "Stripe API operations"
type: concept
category: technology
tags: [stripe, api, rate-limits, search]
---

## Overview

The November 7, 2026 guides cover API request limits and finding objects through search. Stripe describes rate limits as maximums. Only some top-level resources support search.

## Sources

- [[source-stripe-rate-limits]] — API rate limits guide covering live and sandbox maximums, concurrency, 429 diagnostics, load testing and Connect read allocations.
- [[source-stripe-release-phases]] — Product release phases guide covering access, completeness, compatibility expectations and support across private preview, Frontier, public preview and GA.
- [[source-stripe-search]] — November 7, 2026 API Search guide covering query syntax, resource-specific field types, matching rules and operational limits.

## Related

- [[stripe-api-keys]]
- [[stripe-sdks]]
- [[stripe]]

## December 2026 documentation

- [[source-stripe-api-versioning#December 29, 2026 · Set a Stripe API version|Set a Stripe API version]] — Stripe’s December 29, 2026 guide to setting sandbox defaults and selecting request API versions by server-side SDK.
- [[source-stripe-api-versioning#December 29, 2026 · Upgrade your integration|Upgrade your integration]] — December 29, 2026 Stripe API upgrade guide covering request version selection, migration to thin events and staged snapshot webhook upgrades.

- [[source-stripe-api-errors#December 29, 2026 · Error codes|Error codes]] — December 29, 2026 Stripe error code catalog covering Connect account access, v2 Account rejection, approval rules and v1 Customer versus v2 Account remedies.
- [[source-stripe-api-expanding-objects#December 29, 2026 · Expanding responses guide|Expanding responses guide]] — December 29, 2026 · Expanding responses guide — Stripe API v1 `expand`, API v2 `include` and Checkout Session `line_items` retrieval.
- [[source-stripe-api-files-create#December 29, 2026 · File upload guide|File upload guide]] — December 29, 2026 Stripe File upload guide covering browser uploads, back-end file link credentials, retrieval permissions and single-use limits.

- [[source-stripe-api-expanding-objects#December 29, 2026 · Expanding Responses|Expanding Responses]] — Stripe API v1 Expanding Responses reference covering when to use `expand` and how to specify nested and list paths.
- [[source-stripe-api-versioning#December 29, 2026 · Versioning|Versioning]] — Stripe API versioning reference for selecting request versions by client and matching Go webhook endpoints to `stripe.APIVersion`.

- [[source-stripe-rate-limits#December 29, 2026 · Rate limits|Rate limits]] — December 29, 2026 Stripe API rate limits guide covering account creation by version, payouts, claimable sandboxes and HTTP `429` handling.
- [[source-stripe-release-phases#December 29, 2026 · Product release phases|Product release phases]] — Stripe product release phases guide covering access, breaking-change risk and support for private preview, public preview, GA and Frontier.
