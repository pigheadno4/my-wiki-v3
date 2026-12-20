---
title: "Stripe — API v1 List pagination"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/pagination"
raw_files:
  - "stripe-api-pagination-2026-11-07.md"
tags: [stripe, api-v1, pagination, list]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes cursor pagination for ordinary API v1 List operations. Top-level list calls share `limit`, `starting_after` and `ending_before`, and return objects in reverse chronological order. See the [auto-pagination helpers](https://docs.stripe.com/pagination.md#auto-pagination) for traversing all pages through supported client libraries (raw lines 5–11).

- [[source-stripe-api-pagination-auto]] — List traversal helpers in the dated SDK examples.

## Cursors and list response

| Parameter | Use |
| --- | --- |
| `starting_after` | Pass the last object ID from the current page to get the next page. |
| `ending_before` | Pass the first object ID from the current page to get the previous page. |
| `limit` | Page size from 1 to 100. Defaults to 10. |

The two object-ID cursors are mutually exclusive. The response has `object=list`, a paginated `data` array and the list's `url`. When `has_more=false`, the response has reached the end of the list (raw lines 9 and 72–95).

The example first creates a Customer, then lists Customers with `limit=3` and `starting_after`. The non-live response shows one Customer and `has_more=false`. The capture does not specify a version header or illustrate a full multi-page traversal (raw lines 13–70).

- [[raw/stripe-changelog-2011-08-01-lists-provide-total-count-data-field-2026-11-07]] — 2011-08-01 historical Stripe API change. Lists now provide a total count of items and a data field.

- [[raw/stripe-changelog-2014-03-28-lists-no-longer-include-count-field-2026-11-07]] — 2014-03-28 historical Stripe API change. Lists no longer include the count field.

- [[raw/stripe-changelog-2015-09-23-charges-support-offset-list-pagination-source-2026-11-07]] — September 2015 archived List Charges rule requiring a source-type filter when using the deprecated `offset` parameter.

## Related

- [[source-stripe-api-customers-list]] and [[source-stripe-api-invoice-payment-list]] — List endpoint examples.
- [[source-stripe-api-customers-search#Consistency, availability, and pagination]] — separate Search pagination.
- [[source-stripe-api-v2-overview#Lists and response shaping]] — the different v2 list interface (raw lines 97–99).

- [[source-stripe-api-pagination-search]] — Separate v1 Search cursor and response fields.

- [[source-stripe-api-payment-intents-list]] — PaymentIntent List example for ordinary object-ID cursor pagination.

- [[raw/stripe-api-webhook-endpoints-list-2026-11-07]] — Dated List Webhook Endpoints example using v1 cursor paging.

## Raw Sources

- [[raw/stripe-api-pagination-2026-11-07|Stripe API pagination, captured 2026-11-07]]
