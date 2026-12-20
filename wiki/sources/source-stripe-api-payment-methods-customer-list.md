---
title: "Stripe — List a Customer's PaymentMethods"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payment_methods/customer_list"
raw_files:
  - "stripe-api-payment-methods-customer-list-2026-11-07.md"
tags: [stripe, api-v1, payment-methods, customers, pagination]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/customers/{id}/payment_methods`. It requires the Customer path ID. The `2026-10-28.endive` example creates a Customer in setup, then lists with a secret-key placeholder and `limit=3`. The separate response fixture shows a non-live card with a Customer ID and `has_more=false`. The setup example does not show attaching that card (raw lines 5–23, 27–83 and 85–88).

## Filters and paging

- `allow_redisplay` can filter by `always`, `limited` or `unspecified`. The default when unset refers to the PaymentMethod's stored field. See [[stripe-saved-payment-methods|saved payment methods]] for separate Checkout and Elements rendering and consent conditions (raw lines 90–100).
- Set `type` if the consumer expects only one method type. This Customer subresource describes the unfiltered result as including current and future types and lists `custom` as a filter value. The separate [[source-stripe-api-payment-methods-list|PaymentMethods List API]] explicitly excludes `custom` from its unfiltered results. Keep these statements scoped to their endpoints. They do not establish a custom result for a particular Customer (Customer List raw lines 111–112 and 130, generic List raw lines 115–116).
- Use `ending_before` for the previous page or `starting_after` for the next. The limit is 1–100, default 10. The `data` array is empty when no more methods are available (raw lines 102–109 and 173–175).

## Related

- [[source-stripe-api-customers-object]] — Customer object.
- [[source-stripe-payment-methods#PaymentMethod REST routes and events]] — Separate direct and Customer-scoped API operations.
- [[source-stripe-api-pagination]] — Ordinary API v1 pagination.

## Raw Sources

- [[raw/stripe-api-payment-methods-customer-list-2026-11-07|List a Customer's PaymentMethods API, captured 2026-11-07]]
