---
title: "April 2026 preview Reporting Query Runs API v2"
type: source
date_ingested: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/changelog/dahlia/2026-04-22/reporting-query-runs-api-v2"
raw_files:
  - "stripe-changelog-dahlia-2026-04-22-reporting-query-runs-api-v2-2026-11-07.md"
tags: [stripe, reporting, query-runs, sql, api-v2, preview]
---

## April 2026 preview Reporting Query Runs API v2

The April 22, 2026 [[stripe|Stripe]] changelog introduces `V2.Data.Reporting.QueryRun`, with ID prefix `qryrun_`. Create a query run to execute SQL against Stripe data. Retrieve a run to read its status and results. The direct REST upgrade uses `Stripe-Version: 2026-04-22.preview`. The REST table lists Create and Retrieve.

## Result URLs and events

Stripe delivers query results through a pre-signed S3 URL that expires after five minutes. That lifetime applies to the link. The release leaves result retention, URL refresh behavior, result format, and SQL constraints unspecified.

The changelog lists four lifecycle events.

- `v2.data.reporting.query_run.created`
- `v2.data.reporting.query_run.succeeded`
- `v2.data.reporting.query_run.failed`
- `v2.data.reporting.query_run.updated`

- [[source-stripe-data-api#November 2026 Stripe Data API overview]] — The November guide prints the separately dated v2.data.query_run.* family.

Stripe describes scheduled execution, custom analytics, and monitoring as applications an integration can build. The release leaves native scheduling, event ordering, and account eligibility unspecified.

- [[source-stripe-data-api-query-runs#November 2026 ad-hoc Data API Query Runs]] — Ad-hoc Query Runs with dated request, event and result contracts.

## Related Pages

- [[stripe-financial-reporting#Related routes|Financial Reporting routes]]
- [[source-stripe-api-reporting-report-run|Typed v1 Report Runs]]
- [[stripe-sigma-scheduled-query-runs|Sigma Scheduled Query Runs]]
- [[stripe-index#Stripe API changelog navigation|API changelog navigation]]

- [[source-stripe-data-api#November 2026 Stripe Data API overview]] — Data API route choice, report and query jobs, events and data access.

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-04-22-reporting-query-runs-api-v2-2026-11-07|April 2026 preview Reporting Query Runs API v2 changelog]]
