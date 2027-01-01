---
title: "Stripe — Subscription Item object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/subscription_items/object"
raw_files:
  - "stripe-api-subscription-items-object-2026-11-07.md"
tags: [stripe, api-v1, subscriptions, subscription-items, tax-rates, discounts]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `subscription_item`. It identifies the parent [[stripe-subscriptions|Subscription]] and its Price, and gives the item quantity and any current trial. `current_period_start` and `current_period_end` describe this item's own billing window. `billed_until` separately describes the billed period and is nullable and omitted by default. Request it through `expand`. Configured `billing_thresholds` determine when an invoice is sent and the related Subscription advances to a new billing period (raw lines 49–74 and 81–88).

- [[source-stripe-api-subscriptions-object#March 2025 Basil subscription item periods]] — March Basil move to item-level billing periods and separate updated-event evidence.

Item discounts apply before Subscription discounts. Use `expand[]=discounts` to expand each applied discount. If item `tax_rates` are set, the Subscription's `default_tax_rates` do not apply to the item (raw lines 75–76 and 90–91).

The fixture shows a test-mode recurring Price, quantity `2` and empty item `tax_rates`. Use the attribute definitions for the period and expansion rules. The example does not demonstrate payment or settlement (raw lines 9–47 and 57–70).

- [[raw/stripe-changelog-clover-2025-09-30-subscriptions-prebilling-2026-11-07]] — 2025-09-30.preview reference. Dated Subscription Items prebilling preview.

## Related Pages

- [[source-stripe-subscriptions-mixed-interval]] — Item billing periods in mixed interval subscriptions.
- [[source-stripe-subscriptions-coupons#Customer portal and stacking]] — Discount stacking.
- [[source-stripe-subscriptions-modify#November 2026 Subscription Item Update API]] — Direct item updates.

## Raw Sources

- [[raw/stripe-api-subscription-items-object-2026-11-07|Subscription Item object API, captured 2026-11-07]]
