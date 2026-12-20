---
title: "Stripe — Share Your Retail Catalog with Agents"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/agentic-commerce/sellers/use-cases/retail/catalog"
raw_files:
  - "stripe-agentic-commerce-sellers-use-cases-retail-catalog-2026-11-07.md"
tags: [stripe, agentic-commerce, catalog, reports, checkout, promotions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide is for a retail seller with a live [[stripe-agentic-commerce-product-feed|catalog feed]]. It explains export and reconciliation, keeping checkout prices and availability accurate, and offering promotions.

## Export an imported feed

Use **Feed history → Export product feed** in the Dashboard or create a Commerce report. Catalog imports can take up to 15 minutes to appear in the export. The API identifies the product feed report as `catalog_feed.product.1`. Its `data_available_end` shows the most recent available data. Create a report run and poll from `pending` until `succeeded` or `failed`. On success, download the CSV from `result.url`. The file host is separate and the guide shows authenticating the download with a secret key (raw lines 11–68).

## Price and availability at checkout

The guide tells sellers to keep unavailable-item checkout failures below 5%. Combine feed refreshes with incremental price and stock updates, or enable a real-time product price and availability hook. Stripe can query that hook immediately before completion and proactively for low-stock items. The hook must respond within four seconds. If it times out, Stripe continues checkout using feed data. An approval-hook timeout instead declines checkout (raw lines 70–87).

## Promotions

The promotion feed supports targeted or catalog-wide discounts, with automatic application or a redemption code. Targets reference product IDs or item group IDs. The guide says Stripe ignores promotions that do not match active product IDs (raw lines 89–93). See the separate [[source-stripe-agentic-commerce-product-feed|catalog specification]] for exact field and targeting rules.

- [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout#June 2026 Dahlia Product Catalog Import v2 improvements]] — 2026-06-24.dahlia reference. Dated Product Catalog Import changes and separate promotion support.

## Related

- [[stripe-agentic-commerce]] and [[source-stripe-agentic-commerce-for-sellers]] provide seller integration context.
- The capture links [catalog upload](https://docs.stripe.com/agentic-commerce/sellers/use-cases/retail/checkout.md#upload-feed) and [checkout hook configuration](https://docs.stripe.com/agentic-commerce/sellers/use-cases/retail/checkout/hooks.md#product-price-availability).

## Raw Sources

- [[raw/stripe-agentic-commerce-sellers-use-cases-retail-catalog-2026-11-07|Stripe retail catalog operations guide, captured November 7, 2026]]
