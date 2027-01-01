---
title: "November 2026 Advance Billing Test Clock API"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/test_clocks/advance"
raw_files:
  - "stripe-api-test-clocks-advance-2026-12-29.md"
  - "stripe-api-test-clocks-advance-2026-11-07.md"
tags: [stripe, billing, subscriptions, test-clocks, api]
---

## December 29, 2026 · Advance a test clock

The December 29, 2026 Stripe API reference allows a test clock to advance up to six years (72 months) from its current frozen time when it has no subscriptions, subscription schedules or other recurring billing objects. With subscriptions, the maximum remains two intervals of the shortest subscription.

Call `POST /v1/test_helpers/test_clocks/{id}/advance` with the existing clock’s required `id` and a required `frozen_time` later than its current frozen time. Success returns a `TestClock` in `advancing`. Completion occurs when its status changes to `ready`. An unsuccessful call raises an error. The reference gives no separate maximum for a clock with recurring billing objects but no subscriptions.

On November 7, 2026, the reference capped clocks without subscriptions at two years. On December 29, 2026, it specifies six years (72 months) only when subscriptions, subscription schedules and other recurring billing objects are all absent. The future-time requirement and shortest-subscription limit remain unchanged (both captures, lines 42–46). The unchanged example advances more than two years from the setup time, which fits the December limit if the clock has no recurring billing objects (both captures, lines 13–14 and 19–36). The example changes from `2026-10-28.endive` to `2026-12-16.endive` and adds a trailing colon to the curl credential. The prose changes `Ready` and `Advancing` to `ready` and `advancing` (both captures, lines 7, 20–21 and 50). These edits establish neither a rollout date nor a required API version.

Evidence — [[raw/stripe-api-test-clocks-advance-2026-12-29|Advance a test clock, December 29]] · December 29, 2026, lines 5–7, Prerequisites and Request including Response (lines 9–38), Parameters (lines 40–46) and Returns (lines 48–50).

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Start an advance

**December 29 simulation limit.** With no subscriptions, subscription schedules or other recurring billing objects, a clock can advance up to six years from the current frozen time. The two-year limit in the November reference is historical. See [[source-stripe-billing-test-clocks-api-advanced-usage#December 29, 2026 · API and advanced usage|the updated sandbox guide]].

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/test_helpers/test_clocks/{id}/advance`. It requires a Test Clock ID and `frozen_time` later than the current frozen time. The advance can be at most two intervals of the shortest subscription attached to the clock. With no subscriptions, the maximum is two years. The request returns a Test Clock in `advancing` on success or raises an error. The advancement completes when the status transitions to `ready` (raw lines 5–7 and 40–50).

> [!warning] Contradiction
> The `2026-10-28.endive` fixture uses `1577836800` in the setup and non-live advancing response, but targets `1680199613`, more than two years later. The visible setup has no subscription attachment step. The sample leaves the discrepancy with the documented no-subscription maximum unresolved and gives no observed successful execution or completed advance (raw lines 9–38 and 42–43).

## Related Pages

- [[stripe-billing-test-clocks#Creation and advancement]] — billing test-mode clock workflow.
- [[source-stripe-api-test-clocks#Operations and events]] — separate start, ready and failure event triggers.
- [[source-stripe-api-test-clocks-create]] — set the starting frozen time.
- [[source-stripe-api-test-clocks-object]] — object state and timestamps.

## Raw Sources

- [[raw/stripe-api-test-clocks-advance-2026-12-29|December 29, 2026 · Advance a test clock]]

- [[raw/stripe-api-test-clocks-advance-2026-11-07|Advance Billing Test Clock API, captured 2026-11-07]]
