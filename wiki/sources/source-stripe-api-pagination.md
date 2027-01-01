---
title: "Stripe — API v1 List pagination"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/api/pagination"
raw_files:
  - "stripe-pagination-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-deprecate-total-count-expansion-2026-11-07.md"
  - "stripe-api-pagination-2026-11-07.md"
tags: [stripe, api-v1, pagination, list]
---

## November 2026 · pagination

The November 7, 2026 guide supplements the List reference with manual traversal for List and Search, automatic stopping and an ordering exception. Processing only the current page’s `data` can miss objects when `has_more` is true. List calls continue with an object ID, while Search calls use a continuation token. List auto-pagination with `ending_before` returns objects oldest first.

- **How pagination works** — List and Search calls return one page of up to 10 objects by default. Use `limit` to adjust the page size. Objects appear in `data`, normally newest first. Check `has_more` to determine whether additional objects remain.
- **Manual pagination → List** — When `has_more` is true, pass the last object’s ID from the current page as `starting_after` in the next request.
- **Manual pagination → Search** — When `has_more` is true, pass the response’s `next_page` value as `page` in the next request. The v1 Customers example retains the original search query.
- **Manual pagination → List and Search** — Repeat the appropriate request until you have the objects you want or `has_more` is false. The guide supplies these traversal steps separately from the original List reference’s single-page example.
- **Auto-pagination** — Automatic traversal makes successive API calls until `has_more` is false. The guide illustrates this with Ruby’s `auto_paging_each` on a v1 Customers list. When auto-paginating a List endpoint with `ending_before`, results run oldest first. This qualifies the ordinary newest-first ordering described in the List reference.

See [[stripe-pagination]].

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

### March 2025 Basil List total_count expansion removal

The March 31 release pins `Stripe-Version: 2025-03-31.basil` and removes explicit `total_count` expansion on List methods. An expansion attempt returns HTTP 400 with a `property_forbidden` error message. The note also says new users cannot expand it on earlier versions. Integrations sending `include[]=total_count` or `exclude[]=total_count` for pagination should use `has_more` alone. Some top-level resources still return an automatic count on certain nested list fields without either parameter. The note leaves the affected nested fields unnamed (changelog raw lines 9–19, 23–30).

The separate November 7, 2026 [[source-stripe-api-pagination-search#Search pagination and counts|v1 Search reference]] documents the `search_result` envelope, `page` and `next_page`, and an optional expandable `total_count` with documented accuracy up to 10,000 (Search raw lines 73–94). The March change concerns ordinary List requests. See [[source-stripe-api-expanding-objects#Paths and limits|Expansion paths and limits]] and [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

## Related

- [[source-stripe-api-customers-list]] and [[source-stripe-api-invoice-payment-list]] — List endpoint examples.
- [[source-stripe-api-customers-search#Consistency, availability, and pagination]] — separate Search pagination.
- [[source-stripe-api-v2-overview#Lists and response shaping]] — the different v2 list interface (raw lines 97–99).

- [[source-stripe-api-pagination-search]] — Separate v1 Search cursor and response fields.

- [[source-stripe-api-payment-intents-list]] — PaymentIntent List example for ordinary object-ID cursor pagination.

- [[raw/stripe-api-webhook-endpoints-list-2026-11-07]] — Dated List Webhook Endpoints example using v1 cursor paging.

## Raw Sources
- [[raw/stripe-pagination-2026-11-07|pagination · 2026-11-07]]

- [[raw/stripe-changelog-basil-2025-03-31-deprecate-total-count-expansion-2026-11-07|March 31, 2025 Basil List total_count expansion changelog]]
- [[raw/stripe-api-pagination-2026-11-07|Stripe API pagination, captured 2026-11-07]]
