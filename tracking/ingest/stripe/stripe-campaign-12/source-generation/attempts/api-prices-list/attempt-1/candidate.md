---
title: "Stripe — List all prices"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/prices/list"
raw_files:
  - "stripe-api-prices-list-2026-11-07.md"
tags: [stripe, api-v1, prices, catalog, pagination]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `GET /v1/prices` lists active Prices by default and excludes inline Prices from that list. Set `active=false` to request inactive Prices (lines 5–15 and 58–59). The capture does not specify whether the inactive query includes inline Prices. For the separately documented catalog visibility and lifecycle, see [[source-stripe-products-prices#Price Types|Products and Prices]].

## Filters and pagination

- Filter by creation time, currency, Product, recurring fields, or `type` (`one_time` or `recurring`). `lookup_keys` accepts up to 10 keys (lines 61–65 and 73–89).
- Use `starting_after` for the next page or `ending_before` for the previous page. `limit` is 1–100 and defaults to 10. The response dictionary contains a `data` array of up to `limit` [[source-stripe-api-prices-object|Price objects]]. The array is empty when no more are available (lines 67–71 and 82–93).
- The non-live `2026-10-28.endive` illustration requests `limit=3` and shows one active recurring Price and `has_more: false` in the returned list (lines 11–54).

## Raw Sources

- [[raw/stripe-api-prices-list-2026-11-07|List all prices, captured 2026-11-07]]
