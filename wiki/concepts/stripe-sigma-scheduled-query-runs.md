---
title: "Stripe Sigma Scheduled Query Runs"
type: concept
category: technology
tags: [stripe, sigma, scheduled-queries, reporting, files]
---

## Overview

A Sigma Scheduled Query Run describes one execution of a scheduled query. `data_load_time` identifies the snapshot of Stripe data used for that execution.

- [[source-stripe-data-data-freshness#November 2026 Stripe data freshness]] — Dated data availability and freshness by surface.

## Runs and results

A successful run is `completed`. Other documented statuses are `canceled`, `failed` and `timed_out`. Use the run's `result_available_until` for the result download deadline and the run's `error` for failure information when present.

## Events

The November 2026 Sigma API family documents `sigma.scheduled_query_run.created` when a scheduled run finishes. The webhook contains a `ScheduledQueryRun`; check the run's outcome and result fields.

## Related routes

- [[source-stripe-3ds-sigma-query]] — Existing Sigma query examples for 3DS analysis.

- [[stripe-financial-reporting]] — Separate Stripe Financial Reporting Report Types and Report Runs.

- [[source-stripe-data-api-query-runs#November 2026 ad-hoc Data API Query Runs]] — Ad-hoc Query Runs with dated request, event and result contracts.

- [[source-stripe-data-data-freshness#November 2026 Stripe data freshness]] — Dated data availability and freshness by surface.

- [[source-stripe-data-how-sigma-works#November 2026 how Stripe Sigma works]] — Sigma Dashboard schema browser, queries and scheduled workflows.

- [[source-stripe-data-migrate-queries#November 2026 Stripe Sigma query migration]] — Sigma SQL migration conditions and engine compatibility.

- [[source-stripe-data-privy-analytical-data#November 2026 Privy analytical data]] — Privy analytical data access, schemas and dashboard context.

- [[source-stripe-data-query-billing-data#November 2026 querying Billing data with Sigma]] — Sigma Billing data joins, examples and metered usage boundaries.

- [[source-stripe-data-schedule-queries#November 2026 scheduling Stripe Sigma queries]] — November 2026 Dashboard scheduling, subscriber management and authenticated CSV result retrieval.
- [[source-stripe-data-write-queries#November 2026 writing Stripe Sigma queries]] — November 2026 Sigma authoring, assistant modes, query sharing and CSV exports.

## Sources

- [[source-stripe-api-sigma-scheduled-queries]] — November 2026 endpoint map and run-completion webhook.
- [[source-stripe-api-sigma-scheduled-queries-object]] — November 2026 run object, data snapshot, outcomes and result expiry.

## December 2026 documentation

- [[source-stripe-data-write-queries#December 29, 2026 · Write queries|Write queries]] — December 2026 Stripe Sigma guide to writing, saving and sharing Dashboard queries, exporting results and using the public-preview `Queries API`.
