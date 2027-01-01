---
title: "Stripe — API v1 Search pagination"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/pagination/search"
raw_files:
  - "stripe-api-pagination-search-2026-11-07.md"
tags: [stripe, api-v1, pagination, search]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes API v1 Search for supported top-level resources, with Charge, Customer and Subscription examples. Supply a `query` using the linked [Search query language](https://docs.stripe.com/search.md#search-query-language). The optional `limit` is 1–100 and defaults to 10 (raw lines 5–11 and 65–74).

## Search pagination and counts

1. Omit `page` on the first request.
2. Read the `search_result` envelope with its `data`, `url` and `has_more`.
3. When `has_more=true`, pass the response's `next_page` token as `page` on the next request. `has_more=false` marks the end.

`total_count` is omitted by default. Explicitly expand it to include the count, which the reference says is accurate only up to 10,000. This limit concerns count accuracy. See raw lines 73–94 and [[source-stripe-api-expanding-objects]].

- [[source-stripe-api-pagination#March 2025 Basil List total_count expansion removal]] — The March Basil explicit List count removal and has_more migration have separate operation scope.

The Customer Search example queries a name and uses `limit=3`, with no `page` or version header. The non-live response shows one Customer and `has_more=false`. The capture links client-library helpers for Search auto-pagination but provides no package or version guarantees (raw lines 9–63).

- [[raw/stripe-api-products-search-2026-11-07]] — Product Search API. See its strict read-after-write and India availability qualifications.

- [[raw/stripe-api-subscriptions-search-2026-11-07]] — Search Subscriptions API, with strict read-after-write and India availability qualifications.

- [[source-stripe-custom-objects-search#November 2026 Stripe custom object Search v2]] — Custom object full-text and field search, cursors and index conditions.

## Related

- [[source-stripe-api-customers-search#Consistency, availability, and pagination]] — endpoint-specific Search scope.
- [[source-stripe-api-pagination]] — ordinary v1 List object-ID cursors.
- [[source-stripe-api-v2-overview#Lists and response shaping]] — separate v2 List pagination.

- [[source-stripe-dashboard-search#November 2026 Stripe Dashboard search]] — Web Dashboard search fields, shortcuts and scope.

## Raw Sources

- [[raw/stripe-api-pagination-search-2026-11-07|Stripe Search pagination, captured 2026-11-07]]
