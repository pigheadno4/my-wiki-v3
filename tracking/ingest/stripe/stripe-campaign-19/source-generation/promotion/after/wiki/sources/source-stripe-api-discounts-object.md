---
title: "Stripe — Discount object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/discounts/object"
raw_files:
  - "stripe-api-discounts-object-2026-11-07.md"
tags: [stripe, billing, discounts, coupons, checkout, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference describes an applied `discount`. It has an ID, but Stripe says it cannot be fetched directly by ID. Use `expand[]=discounts` on an API call that returns an array of Discount IDs. The object carries source and promotion-code references separately from the applied Discount ID (raw lines 28–35, 54–61).

- [[raw/stripe-changelog-2012-09-24-discounts-no-longer-extraneous-id-field-2026-11-07]] — 2012-09-24 historical Stripe API change. Discounts no longer include an extraneous id field.

## Applied targets and duration

- `checkout_session` identifies the Checkout Session when a coupon was applied to a particular **payment-mode** Session. The reference says that field is absent for subscription mode. It separately describes `subscription` and `subscription_item` for their corresponding applied targets, and `invoice` and `invoice_item` for direct invoice or item applications (raw lines 36–37, 48–52, 63–67).
- `start` is the coupon application time. `end` is the end time for a repeating coupon and null for `once` or `forever`. A null value alone does not distinguish those durations. The example shows a Coupon source, a customer, a test Checkout Session ID and a null `end` (raw lines 9–26, 45–46, 57–61).

## Related

- [[stripe-subscriptions-coupons#Stackable Discounts]] — applied discount context
- [[source-stripe-subscriptions-coupons]] — coupon and promotion code lifecycle
- [[source-stripe-checkout-discounts]] — Checkout integration context

## Raw Sources

- [[raw/stripe-api-discounts-object-2026-11-07|2026-11-07 Discount object API reference]]
