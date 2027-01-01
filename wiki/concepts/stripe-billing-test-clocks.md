---
title: "Stripe Billing Test Clocks"
type: concept
category: technology
tags: [stripe, billing, subscriptions, test-clocks, sandbox]
---

## Overview

Billing Test Clocks control frozen time for test-mode objects and can advance it to exercise state changes and webhook handling. [[source-stripe-api-test-clocks|Test Clocks API family]].

## Clock states

`advancing` means the clock is moving time forward. `ready` means all associated objects reached `frozen_time`. If the clock reaches `internal_failure`, future advance requests fail. See [[source-stripe-api-test-clocks-object#Clock states|the object state definitions]].

- [[source-stripe-api-test-clocks-object#September 2024 Acacia Test Clock status details|September 2024 Acacia Test Clock status details]] — Dated Test Clock response requiredness for the `status_details` hash.

## Creation and advancement

**December 29 simulation limit.** With no subscriptions, subscription schedules or other recurring billing objects, a clock can advance up to six years from the current frozen time. The two-year limit in the November reference is historical. See [[source-stripe-billing-test-clocks-api-advanced-usage#December 29, 2026 · API and advanced usage|the updated sandbox guide]].

- [[source-stripe-api-test-clocks-advance|November 2026 Advance Test Clock API]] — required future time, shortest-subscription and no-subscription limits, and the separate readiness transition.
- [[source-stripe-api-test-clocks-create|November 2026 Create Test Clock API]] — initial frozen time and the permanent Customer attachment.

- [[source-stripe-billing-test-clocks-api-advanced-usage#Create and attach a sandbox simulation]] — November 2026 Dashboard and API simulation setup, v1/v2 attachment timing and existing-Customer limitations.

- [[source-stripe-billing-testing]] — Test your Billing integration.

- [[source-stripe-billing-test-clocks-api-advanced-usage]] — API and advanced usage.

## Events and cleanup

- [[source-stripe-api-test-clocks#Operations and events|Test Clock lifecycle events]] — separate advancement start, readiness, and advancement failure triggers, plus creation and deletion.
- [[source-stripe-api-test-clocks-object#Clock and timestamps|Test Clock scheduled deletion]] — the `deletes_after` field.

- [[source-stripe-billing-test-subscription-cleanup]] — November 2026 guide to simulation deletion, per-run teardown and periodic sandbox maintenance.
- [[source-stripe-billing-test-clocks-api-advanced-usage#Advance, observe and clean up]] — November 2026 simulation monitoring and cleanup, with distinct cancellation and deletion wording.

- [[source-stripe-billing-test-clocks-api-advanced-usage]] — API and advanced usage.

## Related routes

- [[source-stripe-subscriptions-migration-api#Key Patterns]] — Subscription sandbox migration and separate live billing scope.

- [[source-stripe-api-customers-list#Test-clock coverage and pagination]] — Customer List filtering and Test Clock visibility.

- [[source-stripe-api-quotes-list#Test-clock visibility and paging]] — Quote List filtering and separate Test Clock visibility.

- [[source-stripe-billing-testing]] — November 2026 guide to Billing sandbox scenarios, Test Clock trials, simulated renewals and synthetic webhook boundaries.

## Sources

- [[source-stripe-api-test-clocks]] — Test Clocks family and event map.

- [[source-stripe-api-test-clocks-advance]] — Test Clock Advance API.

- [[source-stripe-api-test-clocks-create]] — Test Clock Create API.

- [[source-stripe-api-test-clocks-object]] — Test Clock object fields.

## December 2026 documentation

- [[source-stripe-api-test-clocks-advance#December 29, 2026 · Advance a test clock|Advance a test clock]] — December 29, 2026 Stripe Advance a test clock API reference covering advance limits and the transition from `advancing` to `ready`.

- [[source-stripe-billing-test-subscription-cleanup#December 29, 2026 · Keep test subscriptions lean|Keep test subscriptions lean]] — December 2026 Stripe Billing guide to test clock concurrency, sandbox subscription cleanup and local webhook fixtures with Stripe CLI v1.51.0 or later.

- [[source-stripe-billing-test-clocks-api-advanced-usage#December 29, 2026 · API and advanced usage|API and advanced usage]] — December 2026 Stripe sandbox test clock guide covering advance limits, customer attachment and simulation monitoring.
