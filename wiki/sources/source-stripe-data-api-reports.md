---
title: "November 2026 Stripe Data API Reports v2"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/data/api/reports"
raw_files:
  - "stripe-data-api-reports-2026-12-29.md"
  - "stripe-data-api-reports-2026-11-07.md"
tags: [stripe, data-api, report-runs, financial-reporting]
---

## December 29, 2026 · Run a report from the Reports v2 API

Stripe’s Reports v2 guide shows how to run a predefined financial report or SQL template and retrieve a file or inline rows. The December 29, 2026 capture documents shared result data limits that can block report creation until a specified reset time.

- Grant `data_reports_read` on a restricted key. Inspect the template, then submit its ID or name and accepted parameters to `POST /v2/data/report_runs`. The examples use `2026-10-28.preview`. Use a query run for your own SQL.
- Check the returned `status` before waiting. A matching cached run can already have succeeded. Otherwise, verify webhook signatures and retrieve the run after a success or failure event, or poll until `succeeded`, `failed` or `canceled`. Download URLs last five minutes and runs and results expire 90 days after completion.
- Result data is limited to 50 GB per day and 100 GB per week across report and query runs. For `429` with `report_run_egress_limit_exceeded`, wait until the reset time in the error message. Use exponential backoff for creation-rate, concurrency or global throttling. The separate 5 GB file cap can cause `file_size_above_limit`. Request ZIP compression at creation for large results.

November 7, 2026 documented creation, concurrency and global throttling with exponential backoff, without listing a shared result data quota (lines 289–300). December 29, 2026 adds daily and weekly result data limits shared with query runs and distinguishes the reset-dependent `429` from ordinary throttling (lines 291–303). The preview version, creation and concurrency limits, file cap and retention periods are unchanged (November 7, lines 35–38 and 294–300, December 29, lines 37–40 and 296–303).

Evidence — [[raw/stripe-data-api-reports-2026-12-29|Run a report from the Reports v2 API, December 29]] · Limits, lines 296–303, especially Result data at line 299 and retry guidance at line 303. Create and retrieve runs at lines 100–177, cache matching at lines 179–196 and Organization API key scope at lines 221–289.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-data-api-reports-2026-12-29|December 29, 2026 · Run a report from the Reports v2 API]]

- [[raw/stripe-data-api-reports-2026-11-07|November 7, 2026 Stripe Data API Reports v2]]
