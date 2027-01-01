---
title: "Stripe — List a Customer's PaymentMethods"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payment_methods/customer_list"
raw_files:
  - "stripe-api-payment-methods-customer-list-2026-12-29.md"
  - "stripe-api-payment-methods-customer-list-2026-11-07.md"
tags: [stripe, api-v1, payment-methods, customers, pagination]
---

## December 29, 2026 · List a Customer's PaymentMethods

`GET /v1/customers/{id}/payment_methods` lists PaymentMethods for the Customer identified by the required path `id`. Set `type` if your integration expects only one payment method type.

- Without `type`, this Customer endpoint describes the list as including all current and future types. The optional `allow_redisplay` filter accepts `always`, `limited` or `unspecified`.
- Use `ending_before` for the previous page or `starting_after` for the next. `limit` ranges from 1 to 100 and defaults to 10. The `data` array is empty when no more PaymentMethods are available.

On 2026-11-07, the `type` list went directly from `us_bank_account` to `wechat_pay` (lines 168–169). On 2026-12-29, it included `vipps` between them (lines 168–170). The curl example also changed from `2026-10-28.endive` to `2026-12-16.endive` and added a trailing colon to the secret-key argument (lines 19–22 in both captures). These edits do not establish a rollout date or a new authentication requirement.

Evidence — [[raw/stripe-api-payment-methods-customer-list-2026-12-29|List a Customer's PaymentMethods, December 29]] · Request lines 19–22, Parameters lines 87–112 and 168–172, Returns lines 174–176.

Related — [[stripe]] · [[stripe-saved-payment-methods]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-api-payment-methods-customer-list-2026-12-29|December 29, 2026 · List a Customer's PaymentMethods]]

- [[raw/stripe-api-payment-methods-customer-list-2026-11-07|List a Customer's PaymentMethods API, captured 2026-11-07]]
