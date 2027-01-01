---
title: "Stripe Dashboard Search"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/dashboard/search"
raw_files:
  - "stripe-dashboard-search-2026-12-29.md"
  - "stripe-dashboard-search-2026-11-07.md"
tags: [stripe, dashboard, search, organizations]
---

## December 29, 2026 · Perform searches in the Dashboard

Stripe Dashboard users can search for resources and narrow results by object type or state. The scope of `is:account` depends on whether combined account search is available in their Dashboard.

- With combined account search, `is:account` or `is:accounts` includes non-guest customers, connected accounts and Global Payouts recipients. Otherwise, it returns connected accounts only.
- Use `is:connected_account` for connected accounts, `is:recipient` for Global Payouts recipients and `is:customer` for customers including guests. Organization searches default to all accounts the team member can access. From an individual account, the search dropdown can restrict results to that account.

November 7, 2026 described `is:account` as a connected account and `is:customer` as a customer without specifying guest coverage (lines 68–79). December 29, 2026 documents singular and plural forms, conditional combined account search, explicit guest coverage for `is:customer` and separate connected account and recipient filters (lines 68–80, 96). Both captures retain the same organization access and account selection rules (November lines 133–135, December lines 135–137).

Evidence — [[raw/stripe-dashboard-search-2026-12-29|Perform searches in the Dashboard, December 29]] · Search filters and operators, lines 68–80 and 96. Search across an organization, lines 135–137.

Related — [[stripe]] · [[stripe-dashboard]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-dashboard-search-2026-12-29|December 29, 2026 · Perform searches in the Dashboard]]

- [[raw/stripe-dashboard-search-2026-11-07|Stripe Dashboard search guide]]
