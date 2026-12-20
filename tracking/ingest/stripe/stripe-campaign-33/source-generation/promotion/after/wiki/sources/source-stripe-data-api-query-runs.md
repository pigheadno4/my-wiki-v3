---
title: "November 2026 Ad-hoc Stripe Data API Query Runs"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/api/query-runs"
raw_files:
  - "stripe-data-api-query-runs-2026-11-07.md"
tags: [stripe, data-api, query-runs, sigma]
---

## November 2026 ad-hoc Data API Query Runs

The November 7, 2026 [[stripe|Stripe]] guide documents ad-hoc, asynchronous SQL with `POST /v2/data/query_runs`, a restricted key with `data_queries_read`, and SQL in `query.sql`. The REST examples use `2026-10-28.preview`, the `analytical` dataset and CSV output. The guide says query runs are free through January 31, 2027 and usage-based pricing begins February 1, 2027. [Access and dated pricing](../../raw/stripe-data-api-query-runs-2026-11-07.md#L7-L29) · [Create and preview example](../../raw/stripe-data-api-query-runs-2026-11-07.md#L31-L67)

### Create or reuse a run

A new QueryRun starts with `status=running` and `result=null`. A cache match returns the same ID and creation timestamp, either still running or already succeeded. The match requires the same account or organization and authorized account set, mode, exact SQL text, format and compression, and data watermark `refreshed_at`. All SQL text changes, including whitespace, matter. The previous run must still be running or have succeeded less than seven days ago. Reuse emits no additional `v2.data.query_run.created` event. Check the Create response status before waiting. [Create status](../../raw/stripe-data-api-query-runs-2026-11-07.md#L31-L38) · [Cache match and events](../../raw/stripe-data-api-query-runs-2026-11-07.md#L152-L168)

### Retrieve results and handle failures

- Retrieve by ID. The guide's poller looks for `succeeded`, `failed` or `canceled` and allows for future statuses. With webhooks, verify signatures before using the November guide's `v2.data.query_run.succeeded` and `v2.data.query_run.failed` events and retrieve the run for the result or error. The historical April preview route and scheduled Sigma runs have their own references. [Retrieve and poll](../../raw/stripe-data-api-query-runs-2026-11-07.md#L69-L76) · [November webhook names](../../raw/stripe-data-api-query-runs-2026-11-07.md#L170-L172)
- A CSV URL at `result.file.download_url.url` expires in five minutes. Retrieve again to obtain a fresh URL. The run and results remain available for 90 days after completion, after which Retrieve returns 404. For inline rows, use `include[0]=result.inline`, follow `next_page_url` and keep the same `limit` across page tokens. Start again without a token to change the limit. The default is 100 rows and the maximum is 1,000. [Download, retention and inline paging](../../raw/stripe-data-api-query-runs-2026-11-07.md#L69-L113)
- SQL rejected at initial validation returns HTTP 400 with `query_run_invalid_sql` and creates no run. A later failure leaves a QueryRun with `status=failed` and `status_details`. Its codes include invalid SQL, execution failure, resource limits, file size and internal error. Invalid SQL can include `query_errors` details. Narrow queries or request ZIP compression for results over the 5 GB file limit. [Validation, failures and compression](../../raw/stripe-data-api-query-runs-2026-11-07.md#L174-L224)

### Organization scope and limits

With an Organization API key, omitting `Stripe-Context` queries direct accounts and returns an `account` column to identify each row's source account. Set `Stripe-Context` for a query scoped to one account. [Organization query examples](../../raw/stripe-data-api-query-runs-2026-11-07.md#L226-L263)

The guide gives per-account or per-organization limits of 10 creates per second and 100 running in live mode, or one create per second and 10 running in sandbox. It caps SQL at 100,000 characters and execution at 90 minutes. Global limits can also return HTTP 429, even within tenant limits. The guide recommends exponential backoff. [Run limits and 429 handling](../../raw/stripe-data-api-query-runs-2026-11-07.md#L265-L278)

## Related Pages

- [[source-stripe-data-api#November 2026 Stripe Data API overview|Queries and Reports API overview]]
- [[source-stripe-data-api-schemas#November 2026 Data API schema discovery|Schema discovery]]
- [[source-stripe-data-api-reports#November 2026 Data API Reports v2|Report template runs]]
- [[source-stripe-api-v2-reporting-query-runs#Result URLs and events|April 2026 preview Reporting Query Runs]]
- [[stripe-sigma-scheduled-query-runs#Related routes|Scheduled Sigma query runs and related routes]]

## Raw Sources

- [[raw/stripe-data-api-query-runs-2026-11-07|November 7, 2026 Stripe ad-hoc Data API Query Runs]]
