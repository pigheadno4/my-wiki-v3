---
title: "Stripe — Billing Test Subscription Cleanup"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/testing/bestpractices"
raw_files:
  - "stripe-billing-testing-bestpractices-2026-11-07.md"
tags: [stripe, billing, subscriptions, testing, test-clocks, cleanup]
---

## Test Clocks and per-run teardown

The November 7, 2026 [[stripe|Stripe]] guide describes limiting the background activity that sandbox [[stripe-subscriptions|subscriptions]] generate on infrastructure shared with live workloads. Use a [[stripe-billing-test-clocks|Test Clock]] to move one set of associated objects through renewals, trials, prorations and retries. The shortest billing interval in the simulation governs advancement. Delete the clock during teardown with `DELETE /v1/test_helpers/test_clocks/{id}`. Stripe says this deletes the clock's associated test customers and cancels their subscriptions (raw lines 7–26).

For subscriptions created without a clock, record IDs as soon as creation succeeds and cancel only IDs owned by the current test run. Remove dependent resources in the appropriate order. Run teardown after assertion and setup failures. The Jest example attempts all registered cancellations and reports failures, leaving later recovery to the integration (raw lines 28–62).

## Metadata-backed backup cleanup

Record suite and CI run identifiers in subscription metadata for interrupted runs. Search for matching ownership and cancel only subscriptions older than a threshold longer than the longest expected run. If Search is unavailable, page through Subscription List and locally filter by metadata and creation time. Use test credentials and record cleanup failures (raw lines 64–79).

## Dashboard bulk cancellation

Use bulk cancellation as periodic sandbox maintenance. It appears only with permission to modify subscriptions and when the cleanup eligibility check counts **more than 1,000 subscriptions**. Available options are canceling subscriptions older than 30 days by creation time, or canceling all cancelable test subscriptions. Review the selected scope and displayed count before starting (raw lines 81–95).

The operation only cancels test subscriptions in cancelable statuses. It leaves live subscriptions, Customers, and other test data alone. One cleanup can run in the background per account, and the Dashboard reports completion or failure (raw lines 97–99).

## Synthetic webhook fixtures

The Stripe CLI can forward fixtures to a local handler and supply the listener's signing secret for signature verification. The fixture may create data unrelated to the test's own subscription. Use actual sandbox subscription lifecycle actions to check the complete sequence of API changes and notifications (raw lines 101–117).

## Related Pages

- [[source-stripe-billing-testing]] — general sandbox Billing integration testing.
- [[stripe-billing-test-clocks#Events and cleanup]] — clock events and cleanup.
- [[source-stripe-api-test-clocks-advance]] — separate advancement limits.
- [[source-stripe-subscriptions-cancel#Cancellation paths]] — Subscription cancellation.
- [[stripe-cli]] — local webhook fixture routing.
- [[source-stripe-automated-testing]] — general automated testing.

## Raw Sources

- [[raw/stripe-billing-testing-bestpractices-2026-11-07|Stripe — Billing Test Subscription Cleanup, captured November 7, 2026]]
