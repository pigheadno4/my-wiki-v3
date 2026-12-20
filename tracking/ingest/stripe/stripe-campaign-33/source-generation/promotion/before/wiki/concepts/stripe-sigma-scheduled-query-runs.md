---
title: "Stripe Sigma Scheduled Query Runs"
type: concept
category: technology
tags: [stripe, sigma, scheduled-queries, reporting, files]
---

## Overview

A Sigma Scheduled Query Run describes one execution of a scheduled query. `data_load_time` identifies the snapshot of Stripe data used for that execution.

## Runs and results

A successful run is `completed`. Other documented statuses are `canceled`, `failed` and `timed_out`. Use the run's `result_available_until` for the result download deadline and the run's `error` for failure information when present.

## Events

The November 2026 Sigma API family documents `sigma.scheduled_query_run.created` when a scheduled run finishes. The webhook contains a `ScheduledQueryRun`; check the run's outcome and result fields.

## Related routes

- [[source-stripe-3ds-sigma-query]] — Existing Sigma query examples for 3DS analysis.

- [[stripe-financial-reporting]] — Separate Stripe Financial Reporting Report Types and Report Runs.

## Sources

- [[source-stripe-api-sigma-scheduled-queries]] — November 2026 endpoint map and run-completion webhook.
- [[source-stripe-api-sigma-scheduled-queries-object]] — November 2026 run object, data snapshot, outcomes and result expiry.
