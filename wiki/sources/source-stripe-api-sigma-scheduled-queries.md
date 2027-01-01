---
title: "Stripe — Sigma Scheduled Query Runs"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/sigma/scheduled_queries"
raw_files:
  - "stripe-api-sigma-scheduled-queries-2026-11-07.md"
tags: [stripe, api-v1, sigma, scheduled-queries, webhooks]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] API family for [[stripe-sigma-scheduled-query-runs|Sigma Scheduled Query Runs]] lists `GET /v1/sigma/scheduled_query_runs/{id}` for a single run and `GET /v1/sigma/scheduled_query_runs` for the collection (raw lines 7–15). These are run lookup routes.

## Completion event

The family describes `sigma.scheduled_query_run.created` as occurring whenever a scheduled query run finishes. For a scheduled Sigma query, the webhook contains a `ScheduledQueryRun` object that can be used to retrieve the query results. Completion is the documented event trigger. Use the individual run object to check its status and result fields (raw lines 17–22).

## Related Pages

- [[source-stripe-api-sigma-scheduled-queries-object]] — Status and result fields on an individual run.
- [[stripe-financial-reporting]] — Separate financial Report Types and Report Runs.
- [[source-stripe-3ds-sigma-query]] — Sigma query examples for 3DS authentication analysis.
- [Schedule a Sigma query](https://docs.stripe.com/sigma/scheduled-queries.md) — Setup guide linked by the family.

- [[raw/stripe-api-sigma-scheduled-queries-list-2026-11-07]] — List Sigma Scheduled Query Runs through the documented endpoint.

- [[raw/stripe-api-sigma-scheduled-queries-retrieve-2026-11-07]] — Retrieve a Sigma Scheduled Query Run by Run ID.

- [[source-stripe-data-schedule-queries#November 2026 scheduling Stripe Sigma queries]] — Dashboard query scheduling, settings and result delivery.

## Raw Sources

- [[raw/stripe-api-sigma-scheduled-queries-2026-11-07|Sigma Scheduled Queries API family, captured 2026-11-07]]
