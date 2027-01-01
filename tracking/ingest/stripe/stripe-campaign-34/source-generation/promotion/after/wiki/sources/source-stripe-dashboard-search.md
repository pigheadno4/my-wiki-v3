---
title: "Stripe Dashboard Search"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/dashboard/search"
raw_files:
  - "stripe-dashboard-search-2026-11-07.md"
tags: [stripe, dashboard, search, organizations]
---

## November 2026 Stripe Dashboard search

The November 7 [[stripe|Stripe]] Web Dashboard guide searches resources such as connected accounts, customers, invoices, payouts and products. Initial top matches appear immediately in the described UI. **View all results** or Enter opens grouped matches, then **View all** opens the group with column headings and sorting on some columns. Search can use an object ID, last four digits, payment method, connected business name, receipt number, or dates in several formats. [Search interface and terms](../../raw/stripe-dashboard-search-2026-11-07.md#L9-L24)

### Dashboard query grammar

- Use `field:value` for a field filter, and double quotes for values with spaces or whole phrases. Additional terms narrow matching. Prefix a filter with `-` to exclude its matches. The default lookup chooses likely fields for the term.
- Use `>` or `<` to bound an amount or date. The operator column labels a range `..`, while the rendered amount example shows `amount:50.00…99.99`. The guide gives both spellings in that row without establishing whether they are interchangeable.
- `is:` selects a resource type such as `charge` or `payment`, or a state such as `captured` or `paid`. `type:` separately filters the payment method or Source type.
- For objects with supported metadata, the guide gives examples of a plain value, `key:value`, `metadata:value`, and `metadata:key=value`.

[Filters and range operator](../../raw/stripe-dashboard-search-2026-11-07.md#L26-L66) · [Types, states, combinations and metadata](../../raw/stripe-dashboard-search-2026-11-07.md#L68-L131)

### Organization scope and shared URLs

Organization searches default to all accounts the viewer can access. When viewing a particular account, use the search dropdown to limit results to that account. Search terms are in the URL, so the search can be bookmarked or shared with teammates. Account access still determines the organization results. The guide suggests using wider date or amount ranges where time zones or currency conversion can affect the match. [Organization scope and search URLs](../../raw/stripe-dashboard-search-2026-11-07.md#L133-L145)

## Related Pages

- [[source-stripe-dashboard-basics#November 2026 Stripe Web Dashboard basics]]
- [[source-stripe-api-pagination-search#Search pagination and counts]] — separate REST Search query and paging reference.

- [[source-stripe-get-started-account-profile#November 2026 Stripe account business profile]] — Business profile availability, Dashboard configuration and published profile scope.

## Raw Sources

- [[raw/stripe-dashboard-search-2026-11-07|Stripe Dashboard search guide]]
