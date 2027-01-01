---
title: "November 2026 Create Billing Test Clock API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/test_clocks/create"
raw_files:
  - "stripe-api-test-clocks-create-2026-11-07.md"
tags: [stripe, billing, subscriptions, test-clocks, api]
---

## Create a clock

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/test_helpers/test_clocks` to create a clock that can be attached to new Customers and Quotes. The required `frozen_time` sets its initial frozen timestamp. Optional `customer` attaches an existing Customer. Once attached, a Customer cannot be removed from the clock. Optional `name` has a 300-character maximum (raw lines 5–7 and 33–44).

Success returns the newly created Test Clock and failure raises an error. The `2026-10-28.endive` example sets `frozen_time=1577836800` and shows a non-live `ready` clock with no name. Its timestamps illustrate a response and do not define a lifetime policy (raw lines 9–31 and 46–48).

- [[raw/stripe-changelog-dahlia-2026-05-27-test-clock-creation-customer-parameter-2026-11-07]] — 2026-05-27.dahlia reference. Dated Test Clock Create customer field.

## Related Pages

- [[stripe-billing-test-clocks#Creation and advancement]] — test-mode clock lifecycle.
- [[source-stripe-api-test-clocks-advance]] — the separate operation for advancing time.
- [[source-stripe-api-customers-list#Test-clock coverage and pagination]] and [[source-stripe-api-quotes-list#Test-clock visibility and paging]] — separate visibility rules in Customer and Quote lists.

## Raw Sources

- [[raw/stripe-api-test-clocks-create-2026-11-07|Create Billing Test Clock API, captured 2026-11-07]]
