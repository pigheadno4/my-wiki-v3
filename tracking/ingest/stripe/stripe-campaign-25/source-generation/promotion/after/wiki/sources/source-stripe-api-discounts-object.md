---
title: "Stripe — Discount object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/discounts/object"
raw_files:
  - "stripe-changelog-clover-2025-09-30-add-discount-source-property-2026-11-07.md"
  - "stripe-api-discounts-object-2026-11-07.md"
tags: [stripe, billing, discounts, coupons, checkout, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference describes an applied `discount`. It has an ID, but Stripe says it cannot be fetched directly by ID. Use `expand[]=discounts` on an API call that returns an array of Discount IDs. The object carries source and promotion-code references separately from the applied Discount ID (raw lines 28–35, 54–61).

- [[raw/stripe-changelog-2012-09-24-discounts-no-longer-extraneous-id-field-2026-11-07]] — 2012-09-24 historical Stripe API change. Discounts no longer include an extraneous id field.

## Applied targets and duration

- `checkout_session` identifies the Checkout Session when a coupon was applied to a particular **payment-mode** Session. The reference says that field is absent for subscription mode. It separately describes `subscription` and `subscription_item` for their corresponding applied targets, and `invoice` and `invoice_item` for direct invoice or item applications (raw lines 36–37, 48–52, 63–67).
- `start` is the coupon application time. `end` is the end time for a repeating coupon and null for `once` or `forever`. A null value alone does not distinguish those durations. The example shows a Coupon source, a customer, a test Checkout Session ID and a null `end` (raw lines 9–26, 45–46, 57–61).

## September 2025 Clover Discount source migration

The September 30, 2025 Clover release removes the top-level auto-expanded `Discount.coupon` and adds `Discount.source`. The new hash contains `type`, identifying the kind of object used to calculate and apply the discount, and `coupon`, referencing the Coupon redeemed to create it. Coupon details no longer expand automatically when a Discount is returned, including in event notifications. The change affects response handling while the coupon redemption flow described in the [[source-stripe-subscriptions-coupons|subscription coupon guide]] retains its role.

To read the underlying Coupon’s details, retrieve it separately or expand it through `source`. Expanding a Discount from a parent resource and expanding its Coupon are separate steps. The release gives no exact nested expansion syntax or example of another source type. The direct API upgrade uses `Stripe-Version: 2025-09-30.clover` and calls for upgrading webhook endpoint versions and testing the integration.

## Related

- [[stripe-subscriptions-coupons#Stackable Discounts]] — applied discount context
- [[source-stripe-subscriptions-coupons]] — coupon and promotion code lifecycle
- [[source-stripe-checkout-discounts]] — Checkout integration context

## Raw Sources

- [[raw/stripe-changelog-clover-2025-09-30-add-discount-source-property-2026-11-07|September 30, 2025 Clover Discount source migration changelog]]
- [[raw/stripe-api-discounts-object-2026-11-07|2026-11-07 Discount object API reference]]
