---
title: "November 2026 Stripe Data API Overview"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/api"
raw_files:
  - "stripe-data-api-2026-11-07.md"
tags: [stripe, data-api, api-v2, financial-reporting]
---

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

- [[raw/stripe-data-api-2026-11-07|November 7, 2026 Stripe Data API overview]]
