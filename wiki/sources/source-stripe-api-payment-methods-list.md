---
title: "Stripe — List PaymentMethods"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payment_methods/list"
raw_files:
  - "stripe-api-payment-methods-list-2026-12-29.md"
  - "stripe-api-payment-methods-list-2026-11-07.md"
tags: [stripe, api-v1, payment-methods, customers, pagination]
---

## December 29, 2026 · List PaymentMethods

`GET /v1/payment_methods` lists PaymentMethods and lets callers scope results by Customer ID with `customer` or Account ID with `customer_account`. The December 29, 2026 reference adds `vipps` to the optional `type` filter.

- Specify `type` when expecting one payment method type. Unfiltered results exclude `custom`, although it is an explicit filter value.
- `limit` accepts 1–100 and defaults to 10. Use `ending_before` for the previous page or `starting_after` for the next. An empty `data` array means no more PaymentMethods are available.

The November 7, 2026 `type` list omitted `vipps` (lines 115–175). The December 29, 2026 list includes it (lines 115–176). The example also changes its Stripe API version from `2026-10-28.endive` to `2026-12-16.endive` and adds a trailing colon to the curl username argument (both captures, lines 19–24). The documented scope, pagination and return behavior are unchanged (November 7, lines 88–116 and 177–179, December 29, lines 88–116 and 178–180).

Evidence — [[raw/stripe-api-payment-methods-list-2026-12-29|List PaymentMethods, December 29]] · December 29, 2026, Prerequisites and Request lines 9–25, Parameters lines 88–176, Returns lines 178–180.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/payment_methods`. Use the optional `customer` or `customer_account` query fields to retrieve instruments for a Customer or Account, respectively. The capture describes those fields separately. The [[source-stripe-api-payment-methods-customer-list|Customer-scoped list]] uses a required Customer path ID instead (raw lines 5–7, 18–25 and 100–104).

## Filters and paging

The optional `type` filter targets a type. This route excludes `custom` when unfiltered, while its filter enum includes `custom`. The separate Customer-scoped capture describes unfiltered results as including current and future types and also lists `custom` in its filter enum. The captures establish endpoint-specific wording without ensuring a custom result for a particular account or Customer (List raw lines 115–134 and Customer List raw lines 111–112 and 130).

The optional `allow_redisplay` filter accepts `always`, `limited` or `unspecified`. `unspecified` is the default value of the PaymentMethod's `allow_redisplay` field when that field has not been set. The List reference gives no default for the optional query filter. See [[stripe-saved-payment-methods]] for separate Checkout or Elements display conditions (raw lines 88–98).

Use `ending_before` for the previous page or `starting_after` for the next. `limit` accepts 1–100 and defaults to 10. The response contains the objects in `data`, which is empty when no more methods are available. See [[source-stripe-api-pagination|ordinary API v1 List pagination]] for general rules (raw lines 106–113 and 177–179).

The `2026-10-28.endive` example filters by `type=card` and a Customer ID, with `limit=3`. Its example response shows a non-live card and `has_more=false` (raw lines 9–84).

- [[raw/stripe-changelog-clover-2025-11-17-v2-accounts-payment-methods-2026-11-07]] — 2025-11-17.preview reference. Dated Accounts v2 customer-account filter for PaymentMethod listing.

## Related

- [[stripe-payment-methods]] — Payment method support and integration routes.
- [[source-stripe-payment-methods#PaymentMethod REST routes and events]] — API family and read-scope map.

## Raw Sources

- [[raw/stripe-api-payment-methods-list-2026-12-29|December 29, 2026 · List PaymentMethods]]

- [[raw/stripe-api-payment-methods-list-2026-11-07|List PaymentMethods API, captured 2026-11-07]]
