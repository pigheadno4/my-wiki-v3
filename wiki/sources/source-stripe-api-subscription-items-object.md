---
title: "Stripe — Subscription Item object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/subscription_items/object"
raw_files:
  - "stripe-changelog-dahlia-2026-05-27-subscription-item-billed-until-includable-2026-11-07.md"
  - "stripe-api-subscription-items-object-2026-11-07.md"
tags: [stripe, api-v1, subscriptions, subscription-items, tax-rates, discounts]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `subscription_item`. It identifies the parent [[stripe-subscriptions|Subscription]] and its Price, and gives the item quantity and any current trial. `current_period_start` and `current_period_end` describe this item's own billing window. `billed_until` separately describes the billed period and is nullable and omitted by default. Request it through `expand`. Configured `billing_thresholds` determine when an invoice is sent and the related Subscription advances to a new billing period (raw lines 49–74 and 81–88).

- [[source-stripe-api-subscriptions-object#March 2025 Basil subscription item periods]] — March Basil move to item-level billing periods and separate updated-event evidence.

Item discounts apply before Subscription discounts. Use `expand[]=discounts` to expand each applied discount. If item `tax_rates` are set, the Subscription's `default_tax_rates` do not apply to the item (raw lines 75–76 and 90–91).

The fixture shows a test-mode recurring Price, quantity `2` and empty item `tax_rates`. Use the attribute definitions for the period and expansion rules. The example does not demonstrate payment or settlement (raw lines 9–47 and 57–70).

- [[raw/stripe-changelog-clover-2025-09-30-subscriptions-prebilling-2026-11-07]] — 2025-09-30.preview reference. Dated Subscription Items prebilling preview.

- [[raw/stripe-changelog-dahlia-2026-05-27-subscriptions-billing-schedules-2026-11-07]] — 2026-05-27.dahlia reference. Dated subscription billing schedules and prebilling reference.

### May 2026 preview Subscription Item billed_until expansion

The May 27, 2026 preview stops including `SubscriptionItem.billed_until` in default responses. Request the field through `expand` when needed. Stripe says this omission improves request performance, particularly on calls that return multiple subscriptions, such as List. The direct REST upgrade uses `Stripe-Version: 2026-05-27.preview`.

> [!warning] Dated nullability descriptions
> The May preview REST row changes `nullable(DateTime)` to `DateTime` (changelog raw line 29). The separate November Subscription Item object reference describes `billed_until` as a nullable, includable timestamp (existing object raw lines 57–58). Both direct readers to request inclusion when needed. The captures leave nullability when expanded on the May preview unresolved and give no exact expansion path for every operation.

`billed_until` is a response field. See the separate [[source-stripe-subscriptions-prebilling#`bill_until` and end date|prebilling bill_until input]] and [[source-stripe-api-expanding-objects#Paths and limits|v1 expansion rules]].

## Related Pages

- [[source-stripe-subscriptions-mixed-interval]] — Item billing periods in mixed interval subscriptions.
- [[source-stripe-subscriptions-coupons#Customer portal and stacking]] — Discount stacking.
- [[source-stripe-subscriptions-modify#November 2026 Subscription Item Update API]] — Direct item updates.

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-05-27-subscription-item-billed-until-includable-2026-11-07|May 2026 Subscription Item billed_until expansion changelog]]
- [[raw/stripe-api-subscription-items-object-2026-11-07|Subscription Item object API, captured 2026-11-07]]
