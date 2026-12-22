---
title: "April 2026 preview Reporting Query Runs API v2"
type: source
date_ingested: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/changelog/dahlia/2026-04-22/reporting-query-runs-api-v2"
raw_files:
  - "stripe-reports-query-runs-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-04-22-reporting-query-runs-api-v2-2026-11-07.md"
tags: [stripe, reporting, query-runs, sql, api-v2, preview]
date_updated: 2026-12-21
---

## November 2026 · reports/query-runs

The November 7, 2026 guide documented ad-hoc Sigma SQL execution through `/v2/data/reporting/query_runs`, with examples using `2026-07-29.preview`. It identified the Queries and Reports API as the replacement and recommended `/v2/data/query_runs` for new integrations. The notice did not announce removal of the reporting endpoint.

- The reporting endpoint required an active Sigma subscription and an API key with **Read** access to **Financial Reports** for both creation and retrieval. (Lines 15–21)
- Creation accepted Sigma-compatible SQL in the JSON body’s `sql` field and returned a new `QueryRun` with `status=running` and `result=null`. The guide used the returned ID to retrieve the run and check its status. (Lines 23–61)
- Integrations could poll or listen for `v2.data.reporting.query_run.succeeded` and `v2.data.reporting.query_run.failed`. After success, retrieving the run exposed `result.file.download_url.url`. The example showed a CSV file. (Lines 54–94)
- The download URL expired after five minutes. Retrieving the run again regenerated the URL. Stripe retained results for 90 days. (Lines 90, 165–167)
- An Organization API key without `Stripe-Context` gave the query access to all direct accounts in the organization, with an `account` column identifying each row’s account. Setting `Stripe-Context` to one account scoped the query to that account. (Lines 114–143)
- Each account or organization could have up to 500 simultaneous running queries in live mode or 100 in test mode. Exceeding the limit returned HTTP `429`. Queries running longer than 90 minutes were automatically terminated and marked `failed`. (Lines 153–159)
- The maximum supported result file size was 5 GB. The guide recommended requesting ZIP compression with `result_options.compress_file=true` when reaching that limit. (Lines 96–112, 161–163)
- The replacement API recommendation highlighted schema browsing and inline result rows for new integrations. The reporting endpoint examples used the July preview version, separately from the April changelog. (Lines 9–13, 25–33)

See [[stripe-financial-reporting]].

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

- [[raw/stripe-reports-query-runs-2026-11-07|reports/query-runs · 2026-11-07]]

- [[raw/stripe-changelog-dahlia-2026-04-22-reporting-query-runs-api-v2-2026-11-07|April 2026 preview Reporting Query Runs API v2 changelog]]
