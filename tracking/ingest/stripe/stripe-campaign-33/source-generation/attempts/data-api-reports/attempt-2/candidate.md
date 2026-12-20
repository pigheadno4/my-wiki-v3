---
title: "November 2026 Stripe Data API Reports v2"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/api/reports"
raw_files:
  - "stripe-data-api-reports-2026-11-07.md"
tags: [stripe, data-api, report-runs, financial-reporting]
---

## November 2026 Data API Reports v2

The November 7, 2026 [[stripe|Stripe]] guide shows Reports v2 preview requests with `Stripe-Version: 2026-10-28.preview`. Use a restricted key with `data_reports_read` to list and retrieve report templates and create and retrieve runs. A report is a Stripe-defined report or SQL query template. The caller supplies a report ID or name and parameters. For caller-supplied SQL, follow the separate Query Runs guide. [Report and permission scope](../../raw/stripe-data-api-reports-2026-11-07.md#L5-L15) · [Preview header](../../raw/stripe-data-api-reports-2026-11-07.md#L35-L38)

### Inspect a template and run it

- List via `GET /v2/data/reports`. An exact `name` filter is case-sensitive. The list defaults to 10 rows and accepts 1–1,000. List responses require explicit inclusion of `parameters` or `default_sql` to populate those fields. Retrieve returns parameter definitions by default. On Retrieve, request `default_sql` explicitly for representative SQL, which can be explanatory text when the SQL cannot be exposed. To inspect the exact executed SQL when exposable, retrieve the **ReportRun** with `include[0]=sql`. [List and retrieve templates](../../raw/stripe-data-api-reports-2026-11-07.md#L17-L72) · [Retrieve run SQL](../../raw/stripe-data-api-reports-2026-11-07.md#L163-L172)
- Create via `POST /v2/data/report_runs`. A new run starts `running` with no file. A cache match can return the same ID and creation timestamp, with status still `running` or already `succeeded`. Matching requires the same report, parameters, generated SQL, account or organization and authorized account set, mode, output format, compression and `refreshed_at`. The matching run must still be running or have succeeded less than seven days ago. Reuse emits no new `v2.data.report_run.created` event. Inspect the returned status and use available results immediately when it has already succeeded. [Create and status](../../raw/stripe-data-api-reports-2026-11-07.md#L98-L118) · [Cache match and events](../../raw/stripe-data-api-reports-2026-11-07.md#L177-L194)

### Retrieve results and verify events

Listen for `v2.data.report_run.succeeded` and `v2.data.report_run.failed`, verifying signatures before processing, then retrieve the ReportRun. A poller tracks `succeeded`, `failed` or `canceled` and allows for additional status values. On failure read `status_details`. On success use `result.file.download_url.url`. The URL expires after five minutes and retrieving again produces a fresh URL. The run and results expire 90 days after completion and subsequent retrieval returns 404. The 5 GB file cap can cause `file_size_above_limit`. Request ZIP compression at create for large outputs. Inline pages use `include[0]=result.inline`, default 100 rows and maximum 1,000. Follow `next_page_url` with the same limit throughout the page sequence, or restart without a token to change the limit. [Events, result retrieval and retention](../../raw/stripe-data-api-reports-2026-11-07.md#L120-L175) · [Compression](../../raw/stripe-data-api-reports-2026-11-07.md#L196-L217) · [File size limit](../../raw/stripe-data-api-reports-2026-11-07.md#L289-L298)

### Scope a run and handle throttling

- With an Organization API key, set `Stripe-Context` to the direct account for a one-account report. When requesting a report for a connected account with a template that accepts `connected_account`, pass that account in the parameter and set `Stripe-Context` to the platform that owns it. Multi-account requests omit context. Every report supports concatenation and some support aggregation. Supply `organization_report_granularity` to select a mode when both are available, and omit it for a concatenation-only report. [Direct, connected and multi-account scope](../../raw/stripe-data-api-reports-2026-11-07.md#L219-L287)
- Per account or organization, the guide allows five creates per second and 50 running in live mode, or one per second and 10 running in sandbox. A global cap can also cause HTTP 429 within those limits. The guide recommends exponential backoff. [Rate and concurrency limits](../../raw/stripe-data-api-reports-2026-11-07.md#L289-L300)

## Related Pages

- [[source-stripe-data-api#November 2026 Stripe Data API overview|Queries and Reports API overview]]
- [[source-stripe-data-api-query-runs#November 2026 ad-hoc Data API Query Runs|Ad-hoc SQL Query Runs]]
- [[source-stripe-api-reporting-report-run#Routes and events|Reporting API v1 routes and events]]
- [[stripe-financial-reporting#Report Runs|Financial reporting Report Runs]]
- [[stripe-financial-reporting#Result files and events|Financial reporting result files and events]]

## Raw Sources

- [[raw/stripe-data-api-reports-2026-11-07|November 7, 2026 Stripe Data API Reports v2]]
