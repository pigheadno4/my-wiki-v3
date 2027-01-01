---
title: "Stripe — Update a plan"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/plans/update"
raw_files:
  - "stripe-api-plans-update-2026-11-07.md"
tags: [stripe, api-v1, billing, plans, subscriptions]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/plans/{id}` updates an existing Plan by applying the parameters supplied. Omitted values are preserved, and the Plan ID, amount, currency, and billing cycle are immutable (lines 5–7 and 54–57).

## Legacy Plan update fields

- `active` controls availability for new subscriptions. `nickname` is hidden from customers. An empty metadata value unsets its key, and an empty `metadata` value unsets all keys (lines 59–66).
- `product` can be changed until the Plan has been used in a subscription or subscription schedule. `trial_period_days` sets a default trial length when subscribing a customer using `trial_from_plan=true` (lines 68–72). See [[source-stripe-subscriptions-free-trials|Subscription free trials]] for the separate trial guide.
- The `2026-10-28.endive` example creates a Product and Plan, then sets `metadata[order_id]=6735`. The endpoint returns the updated Plan upon success and raises an error otherwise (lines 9–51 and 74–76).

See [[source-stripe-api-plans-create|Create a plan]] and [[source-stripe-api-plans-list|List all plans]] for the other legacy routes, and [[source-stripe-products-prices|Products and Prices]] for the Price lifecycle.

- [[raw/stripe-changelog-2018-05-21-changing-subscription-new-plan-extends-trial-2026-11-07]] — May 2018 archived plan switch with explicit `trial_from_plan=true` grants the new Plan’s full trial period without subtracting time already served.

- [[source-stripe-subscriptions-free-trials#May 2018 trial_from_plan default and exception]] — 2018-05-21 archived Stripe API reference. Legacy plan-supplied trial default and the already-trialing plan-change exception.

## Raw Sources

- [[raw/stripe-api-plans-update-2026-11-07|Update a plan, captured 2026-11-07]]
