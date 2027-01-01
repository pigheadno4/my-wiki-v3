---
title: "Stripe — SDK auto-pagination"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/pagination/auto"
raw_files:
  - "stripe-api-pagination-auto-2026-11-07.md"
tags: [stripe, sdk, api, pagination, list]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes automatic traversal of List results by Stripe client libraries, using the filters of the initial list call. The capture says curl and the Stripe CLI send raw HTTP requests and do not provide this feature. Use [[source-stripe-api-pagination|v1 List pagination]] for manual requests (raw lines 5–16).

## SDK helper map

| Library | Pattern in this capture |
| --- | --- |
| Ruby | Call `auto_paging_each` on the returned list. |
| Python | Call `auto_paging_iter()` on the returned list. |
| PHP | Call `autoPagingIterator()` on the returned list. |
| Java | Call `autoPagingIterable()` on the returned list. |
| Node | The page shows `for await` over the list call for Node 10+ and `autoPagingEach(onItem)` for older Node. |
| Go | Auto-pagination is on by default. Set `Single=true` in `ListParams` to disable it. |
| .NET | The text names `ListAutoPaging` with the ordinary List parameters. The captured line joins “call” to the method name. |

See raw lines 18–34 for the dated examples. The Node 10+ wording describes the iteration pattern, without establishing runtime support for an installed package version. See [[stripe-node-sdk#Pagination]] and [[source-github-stripe-node#Pagination and Search]] for the separately scoped Node SDK routes.

## Related

- [[source-stripe-api-invoice-payment-list]] — endpoint-specific List filters and manual cursor fields.
- [[source-stripe-api-v2-overview#Lists and response shaping]] — v2 list pagination.

## Raw Sources

- [[raw/stripe-api-pagination-auto-2026-11-07|Stripe API auto-pagination, captured 2026-11-07]]
