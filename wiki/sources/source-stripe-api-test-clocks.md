---
title: "November 2026 Billing Test Clocks API Family"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/test_clocks"
raw_files:
  - "stripe-api-test-clocks-2026-11-07.md"
tags: [stripe, billing, subscriptions, test-clocks, api]
---

## Test-mode clock

The November 7, 2026 [[stripe|Stripe]] reference describes a Test Clock for controlling simulated time for objects in test mode. Create test objects at a frozen time and advance the clock forward to observe webhooks and state changes. After advancement, inspect the scenario, change it, or advance again (raw line 46).

## Operations and events

The family maps Create, Retrieve, List, Delete, and Advance beneath `/v1/test_helpers/test_clocks` (raw lines 7–27). It documents these event triggers (raw lines 29–44).

| Event under `test_helpers.test_clock` | Trigger |
| --- | --- |
| `.created` | Clock created |
| `.advancing` | Clock started advancing |
| `.ready` | Clock transitioned to ready |
| `.internal_failure` | Clock failed to advance its frozen time |
| `.deleted` | Clock deleted |

Beginning an advance and transitioning to ready are distinct. The trigger descriptions do not specify delivery timing or ordering.

## Related Pages

- [[stripe-billing-test-clocks]] — Test Clock states, operations, and cleanup.
- [[source-stripe-api-test-clocks-create]] and [[source-stripe-api-test-clocks-advance]] — exact Create and Advance operation rules.
- [[source-stripe-api-test-clocks-object]] — object fields and lifecycle states.
- [[stripe-subscriptions]] and [[source-stripe-subscriptions-migration-api]] — Billing subscription and migration context.
- [[source-stripe-api-events-types]] — wider event type reference.

- [[raw/stripe-api-test-clocks-list-2026-11-07]] — List Billing Test Clocks using the documented API.

- [[raw/stripe-api-test-clocks-delete-2026-11-07]] — Delete a Test Clock through the documented sandbox operation.

- [[raw/stripe-api-test-clocks-retrieve-2026-11-07]] — Retrieve a Test Clock by Clock ID and distinguish its separate lifecycle state.

## Raw Sources

- [[raw/stripe-api-test-clocks-2026-11-07|Billing Test Clocks API family, captured 2026-11-07]]
