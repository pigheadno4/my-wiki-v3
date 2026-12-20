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

## Creation and advancement

- [[source-stripe-api-test-clocks-advance|November 2026 Advance Test Clock API]] — required future time, shortest-subscription and no-subscription limits, and the separate readiness transition.
- [[source-stripe-api-test-clocks-create|November 2026 Create Test Clock API]] — initial frozen time and the permanent Customer attachment.

## Events and cleanup

- [[source-stripe-api-test-clocks#Operations and events|Test Clock lifecycle events]] — separate advancement start, readiness, and advancement failure triggers, plus creation and deletion.
- [[source-stripe-api-test-clocks-object#Clock and timestamps|Test Clock scheduled deletion]] — the `deletes_after` field.

## Related routes

- [[source-stripe-subscriptions-migration-api#Key Patterns]] — Subscription sandbox migration and separate live billing scope.

- [[source-stripe-api-customers-list#Test-clock coverage and pagination]] — Customer List filtering and Test Clock visibility.

- [[source-stripe-api-quotes-list#Test-clock visibility and paging]] — Quote List filtering and separate Test Clock visibility.

## Sources

- [[source-stripe-api-test-clocks]] — Test Clocks family and event map.

- [[source-stripe-api-test-clocks-advance]] — Test Clock Advance API.

- [[source-stripe-api-test-clocks-create]] — Test Clock Create API.

- [[source-stripe-api-test-clocks-object]] — Test Clock object fields.
