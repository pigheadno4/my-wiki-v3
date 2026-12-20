---
title: "Stripe — The Billing Quote object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/quotes/object"
raw_files:
  - "stripe-api-quotes-object-2026-11-07.md"
tags: [stripe, api-v1, billing, quotes]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. The [[stripe-billing-quotes|Billing Quote]] object carries recipient fields, computed totals and line items, billing-object references, and lifecycle status. `amount_subtotal` precedes discounts and taxes, and `amount_total` follows them. `computed` is the definitive set of totals and line items used to render the Quote (lines 88–113).

## Recipients and line items

The nullable `customer` field describes the recipient Customer and says a Customer is required to finalize. The separate nullable `customer_account` field describes the account representing the customer and says a Customer or account is required to finalize. Both say the supplied value cannot change once specified. The capture leaves Account-only finalization and precedence when both fields are provided unresolved (lines 121–125).

The object omits `line_items` by default. Request that field with `expand`. See the separate ordinary and computed upfront item routes below (lines 154–155).

## Lifecycle and billing outcomes

| Status | Meaning |
| --- | --- |
| `draft` | Editable and unsent. |
| `open` | Finalized and awaiting customer action. |
| `accepted` | Customer accepted, and an invoice, subscription, or subscription schedule has been created. |
| `canceled` | Canceled and no longer valid. |

A unique Quote number is assigned at finalization. A Quote is canceled at `expires_at` if still `open` or `draft`. `status_transitions` records status timestamps. The object reference requires at least one recurring-price line item to create a subscription or subscription schedule. Its acceptance state establishes billing-object creation. Collection is a separate outcome (lines 136–137, 163–194). The non-live example shows `draft` with null billing-object references (lines 46–76).

For Connect application fees, `application_fee_amount` applies only without recurring-price line items. `application_fee_percent` applies only with them and represents the percentage of the subscription invoice total transferred to the application owner’s Stripe account (lines 94–101).

## Related Pages

- [[source-stripe-api-quotes]] — API family and events.
- [[source-stripe-api-quotes-finalize]] and [[source-stripe-api-quotes-accept]] — separate lifecycle operations.
- [[source-stripe-api-quotes-line-items-list]] and [[source-stripe-api-quotes-line-items-upfront-list]] — ordinary and computed upfront collections.
- [[source-stripe-products-prices]] — catalog context for Quotes.

## Raw Sources

- [[raw/stripe-api-quotes-object-2026-11-07|The Quote object, captured 2026-11-07]]
