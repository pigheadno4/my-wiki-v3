---
title: "Stripe Custom Object Search v2"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/custom-objects/search"
raw_files:
  - "stripe-custom-objects-search-2026-11-07.md"
tags: [stripe, custom-objects, api-v2, search]
---

## November 2026 Stripe custom object Search v2

The November 7 [[stripe|Stripe]] Custom Objects Search API scopes a query to one definition, account and mode. Search filters or sorts records. Use List to page through all records, and retrieve by ID for read-after-write. Search is eventually consistent: new or changed records can take up to ten seconds to reflect their new values, and recently deleted records can remain in results. [Search scope](../../raw/stripe-custom-objects-search-2026-11-07.md#L9-L13)

### JSON query and continuation

POST to `/v2/extend/objects/<plural_name>/search` with `query` and optional `sort` in JSON. Supply `limit` in the URL and choose the definition version with `Stripe-Custom-Object-Versions`. The fixture uses `Stripe-Version: 2026-10-28.preview`. A `v2.search_result` page has `data` with matching records. The page size defaults to 10 and can be up to 100. `total_count` is exact through 10,000 and capped there. Continue by POSTing to `next_page_url` with the same headers and body, including unchanged query and sort. A null URL ends traversal. [Request, response and paging](../../raw/stripe-custom-objects-search-2026-11-07.md#L11-L55)

### Query matching and sort

- Query declared fields as `fields['<field_name>']`; use `id`, `created`, and `updated` directly. Use up to ten clauses. Space or `and` requires all clauses, `or` requires any. Mixing `and` and `or` or using parentheses is unsupported.
- String equality matches adjacent case-insensitive words in order. Contains (`~`) requires at least three characters. Search indexes and returns the first 1,024 characters; by-ID retrieval gives the full value.
- References match by ID. Monetary filters compare `amount` in minor units or compare `currency`. A clause can match any array item, while combined AND clauses on the same array field must match the same item. Decimal comparators use floating-point precision.
- Sort lists fields in ascending order unless a field has a descending `-` prefix. Arrays cannot be sorted. Monetary amounts sort by amount. When `sort` is omitted, creation time is newest first.

[Query and sort scope](../../raw/stripe-custom-objects-search-2026-11-07.md#L57-L93)

The error table distinguishes invalid queries and operators, undeclared fields, short Contains terms and invalid limits from empty or missing query, pagination body mismatch and version errors. Use the distinct API v1 source for v1 Search pagination. [Error families](../../raw/stripe-custom-objects-search-2026-11-07.md#L95-L102)

## Related Pages

- [[stripe-apps#Application Model]]
- [[source-stripe-custom-objects-records#November 2026 Stripe custom object records]]
- [[source-stripe-custom-objects-versioning#November 2026 Stripe custom object schema versioning]]
- [[source-stripe-api-pagination-search#Search pagination and counts]]

## Raw Sources

- [[raw/stripe-custom-objects-search-2026-11-07|Custom objects Search v2 guide]]
