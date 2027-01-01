---
title: "November 2026 Stripe Data API Overview"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/data/api"
raw_files:
  - "stripe-data-api-2026-12-29.md"
  - "stripe-data-api-2026-11-07.md"
tags: [stripe, data-api, api-v2, financial-reporting]
---

## December 29, 2026 · Access Stripe data with the API

Use Stripe’s Queries API for ad-hoc SQL and Reports API for parameterized reports. Check the returned run’s status before waiting and distinguish result data limits from temporary rate limits when handling HTTP `429`.

- Send a restricted key in `Authorization` and a `Stripe-Version` header for v2. Grant `data_queries_read` for schemas and query runs or `data_reports_read` for reports and report runs. The schema example uses `2026-10-28.preview`. With an Organization API key, omitting `Stripe-Context` covers every direct account. Set it to select one account.
- Submit `query.sql` or a report name or ID and its parameters. A new run starts in `running`, but an identical existing run may already have succeeded. Retrieve the returned ID for CSV or inline rows. Files are capped at 5 GB and retained for 90 days. Retrieve again to renew a five-minute download URL.
- Query and report runs share 50 GB per UTC day and 100 GB per week per account or organization, with separate live and sandbox allowances. Weeks start Thursday at 00:00 UTC. Successful runs count at result file size, compressed if `zip` was requested. For `query_run_egress_limit_exceeded` or `report_run_egress_limit_exceeded`, wait until the stated reset time. Use exponential backoff for rate or concurrency limits.

November 7, 2026 described create responses as `running` and recommended exponential backoff for `429` responses (lines 34, 80, 123–130). December 29, 2026 explicitly covers reuse of identical query and report runs and adds shared result data limits with a reset-dependent retry rule (lines 34, 80, 127–131). The MCP mapping for Stripe-defined reports changes from `stripe_reports` to `stripe_analytics` (both captures, line 98). December’s failed-query webhook list adds `execution_failed` and `resource_limit_exceeded` and allows for future codes. November already documented `resource_limit_exceeded` for timeouts (both captures, lines 107 and 125). Permissions, result retrieval and run creation and concurrency limits remain unchanged (both captures, lines 48–70, 82–94 and 123–126).

Evidence — [[raw/stripe-data-api-2026-12-29|Access Stripe data with the API, December 29]] · December 29, 2026, Create a run, line 80, and Limits, lines 123–131. See also Use the Stripe MCP and Webhooks, lines 98–107.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe Data API overview

The November 7, 2026 [[stripe|Stripe]] Queries and Reports API guide describes a single `analytical` dataset shared with the Dashboard schema browser and Sigma. A `Schema` describes a table, and a `Report` is a named parameterized template. Use `QueryRun` for ad-hoc SQL in `query.sql` or `ReportRun` with a report name or ID and that report's parameters. Search and schema discovery have their own routes. [Dataset and resource scope](../../raw/stripe-data-api-2026-11-07.md#L7-L46)

### Authenticate and create an asynchronous run

Use a restricted key in `Authorization` and send `Stripe-Version` for v2 requests. The capture's schema request pins `2026-10-28.preview`. Grant `data_queries_read` for schemas and QueryRuns, and `data_reports_read` for reports and ReportRuns. Creating either run is a read of the underlying data. The overview describes a fresh run returning an ID with `status=running`. The separate Reports v2 guide documents a cache match returning the same existing ReportRun ID, which can be already succeeded. Check the ReportRun status before waiting, since reuse emits no new creation event. [Permissions, header and create](../../raw/stripe-data-api-2026-11-07.md#L48-L80) · [ReportRun create status](../../raw/stripe-data-api-reports-2026-11-07.md#L98-L100) · [Reports v2 reuse](../../raw/stripe-data-api-reports-2026-11-07.md#L177-L194)

- [[source-stripe-data-api-query-runs#November 2026 ad-hoc Data API Query Runs]] — The Query Runs guide separately documents reuse with the same ID and no new creation event. A matched run may already have succeeded.

### Retrieve files, page rows or wait for events

- On success, retrieve the same run and read `result.file.download_url.url`. The CSV link expires after five minutes. Retrieve again for a fresh URL. Results are retained for 90 days and capped at 5 GB per file. Request `result_options.compression=zip` at create for large results. For inline rows, retrieve with `include[0]=result.inline`, from 100 rows by default up to 1,000 per page. Keep `limit` constant in a pagination sequence. [Result files and inline rows](../../raw/stripe-data-api-2026-11-07.md#L82-L94)
- The November overview names `v2.data.query_run.succeeded`, `v2.data.query_run.failed`, `v2.data.report_run.succeeded` and `v2.data.report_run.failed`. Verify webhook signatures before processing. The QueryRun instruction is to retrieve the same run after a success or failure event and read `result` or `status_details`. Its Webhooks section lists `query_run_invalid_sql`, `file_size_above_limit` and `internal_error`. The distinct April 22, 2026 Dahlia preview changelog lists `v2.data.reporting.query_run.*` event names. The two captures document different namespace literals and leave their relationship unspecified. [November events and handling](../../raw/stripe-data-api-2026-11-07.md#L100-L107) · [April preview event literals](../../raw/stripe-changelog-dahlia-2026-04-22-reporting-query-runs-api-v2-2026-11-07.md#L7-L18)
- In the overview's Stripe MCP section, `stripe_analytics` calls `POST /v2/data/query_runs` and `stripe_reports` calls `POST /v2/data/report_runs`. [MCP tool mappings](../../raw/stripe-data-api-2026-11-07.md#L96-L98)

### Organization scope and limits

With an Organization API key, omit `Stripe-Context` to run across the direct accounts in the organization. Query results include an `account` column. Set `Stripe-Context` to scope to a single account. Report templates supporting both modes can use `organization_report_granularity=concatenated_report` or `aggregated_report`. [Organization requests](../../raw/stripe-data-api-2026-11-07.md#L109-L116)

Live create rates per account or organization are 10 QueryRuns and five ReportRuns per second, with up to 100 and 50 running, respectively. Sandbox rates are one create per second and up to 10 running for each. SQL queries longer than 90 minutes fail with `resource_limit_exceeded`. Global limits can return HTTP 429 within the account or organization limits. The guide recommends exponential backoff for 429 responses. [Run and file limits](../../raw/stripe-data-api-2026-11-07.md#L118-L130)

## Related Pages

- [[source-stripe-data-api-schemas#November 2026 Data API schema discovery|Schema discovery]]
- [[source-stripe-data-api-search#November 2026 Data API resource search|Data API resource search]]
- [[source-stripe-data-api-query-runs#November 2026 ad-hoc Data API Query Runs|Ad-hoc Query Runs]]
- [[source-stripe-data-api-reports#November 2026 Data API Reports v2|Reports v2 and cached runs]]
- [[source-stripe-api-v2-reporting-query-runs#Result URLs and events|April preview Reporting Query Runs API v2]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-api-2026-12-29|December 29, 2026 · Access Stripe data with the API]]

- [[raw/stripe-data-api-2026-11-07|November 7, 2026 Stripe Data API overview]]
