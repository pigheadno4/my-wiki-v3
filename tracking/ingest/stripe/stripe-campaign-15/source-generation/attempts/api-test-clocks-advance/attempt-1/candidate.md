---
title: "November 2026 Advance Billing Test Clock API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/test_clocks/advance"
raw_files:
  - "stripe-api-test-clocks-advance-2026-11-07.md"
tags: [stripe, billing, subscriptions, test-clocks, api]
---

## Start an advance

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/test_helpers/test_clocks/{id}/advance`. It requires a Test Clock ID and `frozen_time` later than the current frozen time. The advance can be at most two intervals of the shortest subscription attached to the clock. With no subscriptions, the maximum is two years. The request returns a Test Clock in `advancing` on success or raises an error. The advancement completes when the status transitions to `ready` (raw lines 5–7 and 40–50).

> [!warning] Contradiction
> The `2026-10-28.endive` fixture uses `1577836800` in the setup and non-live advancing response, but targets `1680199613`, more than two years later. The visible setup has no subscription attachment step. The sample leaves the discrepancy with the documented no-subscription maximum unresolved and gives no observed successful execution or completed advance (raw lines 9–38 and 42–43).

## Related Pages

- [[stripe-billing-test-clocks#Creation and advancement]] — billing test-mode clock workflow.
- [[source-stripe-api-test-clocks#Operations and events]] — separate start, ready and failure event triggers.
- [[source-stripe-api-test-clocks-create]] — set the starting frozen time.
- [[source-stripe-api-test-clocks-object]] — object state and timestamps.

## Raw Sources

- [[raw/stripe-api-test-clocks-advance-2026-11-07|Advance Billing Test Clock API, captured 2026-11-07]]
