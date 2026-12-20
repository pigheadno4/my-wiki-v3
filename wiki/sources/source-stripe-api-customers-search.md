---
title: "Stripe — Search Customers"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customers/search"
raw_files:
  - "stripe-api-customers-search-2026-11-07.md"
tags: [stripe, customers, billing, search, pagination, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] Customers v1 REST reference documents `GET /v1/customers/search` for previously created Customers. It requires a string `query` in the [Stripe Search Query Language](https://docs.stripe.com/search.md#search-query-language). The separate [Customer query field list](https://docs.stripe.com/search.md#query-fields-for-customers) is the field reference. The `2026-10-28.endive` example combines a name and metadata query and shows a test-mode match (raw lines 5–16, 18–58, 60–63).

## Consistency, availability, and pagination

Stripe says to avoid Search in read-after-write flows requiring strict consistency. The capture describes indexing in less than a minute in normal operating conditions and occasional propagation delays of up to an hour during outages. It says Search is unavailable to merchants in India (raw line 7).

Omit `page` on the first call. Use the returned `next_page` value to request another page. `limit` accepts 1–100 and defaults to 10. A query with no matches returns an empty `data` array (raw lines 65–73).

## Related

- [[stripe-subscriptions#Customer Models]] — Customers v1 and Accounts v2 contexts
- [[source-stripe-api-customers-list]] and [[source-stripe-api-customers-retrieve]] — separate collection list and ID lookup
- [[source-stripe-accounts-v2-use-accounts-as-customers]] — customer-configured Accounts v2

## Raw Sources

- [[raw/stripe-api-customers-search-2026-11-07|2026-11-07 Search customers API reference]]
