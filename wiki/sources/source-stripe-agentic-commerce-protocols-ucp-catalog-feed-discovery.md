---
title: "Stripe — Catalog Feed Discovery"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-agentic-commerce-product-feed]
canonical_url: "https://docs.stripe.com/agentic-commerce/protocols/ucp/catalog-feed-discovery"
raw_files:
  - "stripe-agentic-commerce-protocols-ucp-catalog-feed-discovery-2026-12-29.md"
---

## December 29, 2026 · Catalog Feed Discovery

Stripe’s Catalog Feed Discovery guide shows agents and platforms implementing UCP as a platform how to discover sellers with confirmed agreements and download verified, complete catalog snapshots for one market. Each seller’s UCP profile identifies whether it supports catalog feeds.

- Use a restricted or secret key from the agent’s Stripe account in the matching sandbox or live environment. Keep the key out of code. Follow returned URLs and read feed IDs from responses.
- Read the top-level and seller UCP profiles without authentication. Use the same bearer key for the directory, feed list and manifest. Presigned file downloads need no API key.
- Check for `dev.ucp.shopping.catalog.feed` and read the listing endpoint from `ucp.capabilities["dev.ucp.common.feed"][0].config.endpoint`. Skip unsupported formats and select the matching market if multiple feeds appear.
- Download all files before snapshot expiry, 24 hours after generation. Verify each compressed file against its manifest digest before decompressing it. Poll every `interval` and replace the stored catalog only when `generated_at` is newer.
- For UCP checkout, use the unprefixed variant SKU as the `id` and create a checkout only when that variant’s `metadata.checkout_eligible` is `true`.
- The December 29, 2026 capture shows feed examples using `2027-01-07` and draft UCP specifications. These examples do not establish live availability.

Evidence — [[raw/stripe-agentic-commerce-protocols-ucp-catalog-feed-discovery-2026-12-29|Catalog Feed Discovery, December 29]] · December 29, 2026 capture, lines 7–28 for audience, agreements and environment, 30–38 and 69–113 for directory discovery, authentication and pagination, 115–169 for seller capabilities and lookup fallback, 171–216 for feed selection and refresh, 218–272 for manifest expiry, verification and snapshot replacement, and 274–315 for product records, variant metadata and checkout eligibility.

## Related

[[stripe]] · [[stripe-agentic-commerce-product-feed]]

## Raw Sources

- [[raw/stripe-agentic-commerce-protocols-ucp-catalog-feed-discovery-2026-12-29|December 29, 2026 · Catalog Feed Discovery]]

