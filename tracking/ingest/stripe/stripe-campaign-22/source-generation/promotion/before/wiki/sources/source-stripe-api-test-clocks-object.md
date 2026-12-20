---
title: "November 2026 Billing Test Clock Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/test_clocks/object"
raw_files:
  - "stripe-api-test-clocks-object-2026-11-07.md"
tags: [stripe, billing, subscriptions, test-clocks, api]
---

## Clock and timestamps

The November 7, 2026 [[stripe|Stripe]] reference defines `test_helpers.test_clock`. `created` records when the object was created in Unix seconds, `frozen_time` gives the time at which its associated objects are frozen, and `deletes_after` is the scheduled automatic deletion time. The non-live fixture shows one ready clock. Its timestamps give no general lifetime or deletion outcome (raw lines 9–20 and 22–43).

## Clock states

- `advancing` means the clock is advancing time for associated objects.
- `ready` means all associated objects have reached `frozen_time`.
- `internal_failure` means the advance failed and future requests to advance time will fail.

The `status_details` object describes the current state. The reference links its nested schema (raw lines 45–58).

## Related Pages

- [[stripe-billing-test-clocks#Clock states]] — test-mode lifecycle context.
- [[source-stripe-api-test-clocks#Operations and events]] — lifecycle event triggers and operation routes.
- [[source-stripe-api-test-clocks-advance]] — required time and advancement limits.
- [[source-stripe-subscriptions-migration-api]] — sandbox migration context.

## Raw Sources

- [[raw/stripe-api-test-clocks-object-2026-11-07|Billing Test Clock object, captured 2026-11-07]]
