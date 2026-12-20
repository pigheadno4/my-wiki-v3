---
title: "Stripe — List Subscriptions"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/subscriptions/list"
raw_files:
  - "stripe-api-subscriptions-list-2026-11-07.md"
tags: [stripe, api-v1, billing, subscriptions, pagination, test-clocks]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/subscriptions` to list [[stripe-subscriptions|Subscriptions]]. Omitting `status` excludes canceled subscriptions. `status=canceled` includes canceled subscriptions belonging to deleted Customers. `ended` selects canceled and incomplete-payment-expired subscriptions. `all` selects all statuses within the requested list scope (raw lines 5–7 and 197–209).

## Filters and pagination

`current_period_end` filters on the minimum item period end, and `current_period_start` on the maximum item period start. Other filters cover `automatic_tax`, collection method, creation time, Customer ID, customer Account ID and recurring Price ID (raw lines 159–192).

`test_clock` selects Subscriptions associated with the named clock. If both `test_clock` and `customer` are omitted, the response excludes Subscriptions with test clocks. This rule names `customer` specifically and leaves the effect of supplying `customer_account` unresolved (raw lines 179–183 and 211–212).

`ending_before` and `starting_after` use object IDs to navigate to the previous and next pages. `limit` accepts 1–100 and defaults to 10. The `2026-10-28.endive` secret-key fixture sets `limit=3` and returns an `active`, non-live Subscription with `test_clock=null` and a list-level `has_more=false`. The example covers one response (raw lines 11–25, 127–145, 185–195 and 214–216).

- [[raw/stripe-changelog-2016-07-06-filter-canceled-subscriptions-retrieve-individually-2026-11-07]] — 2016-07-06 historical Stripe API note. Filter lists of subscriptions for canceled subscriptions.

## Related Pages

- [[source-stripe-subscriptions-overview]] — Subscription lifecycle and payment status.
- [[source-stripe-subscriptions-mixed-interval]] — Separate multiple-item billing period guidance.
- [[source-stripe-api-subscription-items-object]] — Item-level billing period fields.

## Raw Sources

- [[raw/stripe-api-subscriptions-list-2026-11-07|List Subscriptions API, captured 2026-11-07]]
