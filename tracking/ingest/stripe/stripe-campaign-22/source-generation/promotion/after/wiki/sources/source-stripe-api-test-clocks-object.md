---
title: "November 2026 Billing Test Clock Object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/test_clocks/object"
raw_files:
  - "stripe-changelog-acacia-2024-09-30-make-testclock-status-details-required-2026-11-07.md"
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

- [[raw/stripe-changelog-acacia-2024-09-30-support-status-details-test-clock-2026-11-07]] — Acacia Test Clock advance target_frozen_time in the title and addition of the status_details resource hash in the REST table.

### September 2024 Acacia Test Clock status details

In `2024-09-30.acacia`, the changelog changes the `TestHelpers.TestClock.status_details` hash from optional to required on the Test Clock resource. The requiredness applies to the resource field. The note provides no new Create input, nested member guarantees or state-transition rules (Changelog raw lines 5–21 and 57–64).

Python's binding changes `Optional[StatusDetails]` to `StatusDetails`, and Node.js marks `status_details` required. Ruby, PHP, Java, Go and .NET list no binding change. Package upgrade guidance is separate (Changelog raw lines 23–53 and 68–141).

The November 2026 Test Clock Object attributes describe `status_details`, while its unversioned, non-live `ready` example omits it (Object raw lines 9–20 and 57–58). The fixture leaves the API response's field presence at runtime unresolved and supplies no readiness condition for `status_details`.

## Related Pages

- [[stripe-billing-test-clocks#Clock states]] — test-mode lifecycle context.
- [[source-stripe-api-test-clocks#Operations and events]] — lifecycle event triggers and operation routes.
- [[source-stripe-api-test-clocks-advance]] — required time and advancement limits.
- [[source-stripe-subscriptions-migration-api]] — sandbox migration context.

## Raw Sources

- [[raw/stripe-changelog-acacia-2024-09-30-make-testclock-status-details-required-2026-11-07|Required Test Clock status details hash, API 2024-09-30.acacia]]
- [[raw/stripe-api-test-clocks-object-2026-11-07|Billing Test Clock object, captured 2026-11-07]]
