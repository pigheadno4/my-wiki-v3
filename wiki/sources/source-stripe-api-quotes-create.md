---
title: "Stripe — Create a Billing Quote"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/quotes/create"
raw_files:
  - "stripe-api-quotes-create-2026-11-07.md"
tags: [stripe, api-v1, billing, quotes, subscriptions]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/quotes` returns a [[source-stripe-api-quotes-object|Quote object]] that models prices and services for a customer. The Dashboard Quote template can supply default header, description, footer, and expiration values. A draft or open Quote is canceled at its expiration (lines 5–7, 128–150 and 173–175).

- [[source-stripe-subscriptions-schedules#July 2026 Dahlia invoice customization and schedule phases]] — 2026-07-29.dahlia reference. Dated invoice descriptions, footers and custom fields across named inputs.

## Recipient and clone rules

- The optional `customer` field says a Customer is required before finalization. The separate optional `customer_account` description says a Customer or account is required before finalization. Each says the value cannot change once specified. The capture leaves Account-only finalization and precedence when both fields are sent unresolved (lines 119–123).
- `from_quote` clones a Quote into `draft` and can be combined only with `expires_at` (lines 144–145).

## Recurrence and fees

A subscription or subscription schedule requires at least one recurring-price line item. When the Quote produces one of those resources, a future `subscription_data[effective_date]` yields a subscription schedule. Otherwise, it yields a subscription (lines 164–165). See [[stripe-subscriptions-schedules|Subscription schedules]].

`application_fee_amount` requires no recurring-price line items. `application_fee_percent` requires at least one and describes a 0–100 percentage of the subscription invoice total, with at most two decimal places (lines 104–108).

The `2026-10-28.endive` fixture uses a monthly Price prerequisite, but its non-live draft response has `computed.recurring: null` and shows upfront totals. The fixture leaves that mismatch unresolved (lines 13–27, 31–57 and 75–91).

## Related Pages

- [[stripe-billing-quotes]] and [[source-stripe-api-quotes]] — Quote lifecycle and API routes.
- [[source-stripe-api-quotes-finalize]] and [[source-stripe-api-quotes-accept]] — separate operations.
- [[source-stripe-products-prices]] — catalog context.

## Raw Sources

- [[raw/stripe-api-quotes-create-2026-11-07|Create a quote, captured 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-quotes-create-2026-11-07|quotes/create · 2026-11-07]] — Create, send, and accept a quote using the Dashboard or API.
  - Dashboard `?testing-method=without-code` (uncollected)
  - API `?testing-method=with-code` (uncollected)
