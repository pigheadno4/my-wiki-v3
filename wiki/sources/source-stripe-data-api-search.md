---
title: "November 2026 Stripe Data API Resource Search"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/data/api/search"
raw_files:
  - "stripe-data-api-search-2026-12-29.md"
  - "stripe-data-api-search-2026-11-07.md"
tags: [stripe, data-api, search, financial-reporting]
---

## December 29, 2026 · Search data resources

Stripe’s `Data Search API` preview ranks schemas, metrics and reports accessible to the authenticated account. Search returns metadata and leaves execution to the relevant API.

- Send `query` to `POST /v2/data/operations/search` with an API key and `Stripe-Version` set to `2026-10-14.preview` or a later preview. Search needs no specific key permission. Metric matches require `Metrics API` preview access.
- Omit `catalogs` to search all three catalogs or select one or more of `schemas`, `metrics` and `reports`. Search returns a single page with a maximum set by `limit`, which defaults to 5 and accepts 1–20. Compare `relevance_score` only within a response. Empty results can reflect access restrictions.
- Inspect matches before execution. Use a schema’s execution identifier as the SQL table name. Query runs require `data_queries_read`, metric queries require `data_metrics_read` and report runs require `data_reports_read`. Execution instructions identify the API but leave request construction to its guide.

November 7, 2026 documented `Analytics API` preview access for metrics and MCP search through `stripe_discovery`, followed by `stripe_analytics` or `stripe_reports` for execution (lines 27, 95–105). December 29, 2026 names the `Metrics API` preview and directs MCP users to the `stripe_data_search` intent of `stripe_analytics`, with execution through that same tool (lines 27, 101–111). The SQL guide link moved from `/data/api/query-runs.md` to `/data/api/queries.md`. The example header advanced from `2026-10-14.preview` to `2026-10-28.preview`, while the documented minimum remained `2026-10-14.preview`. Search limits and execution permissions stayed the same (November 7, lines 25–38, 95–99 and December 29, lines 25–38, 101–105).

Evidence — [[raw/stripe-data-api-search-2026-12-29|Search data resources, December 29]] · December 29, 2026, lines 23–49 for search and ranking, 93–105 for context and execution, and 107–115 for MCP and empty results.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Data API resource search

The November 7, 2026 [[stripe|Stripe]] Data Search preview returns ranked metadata for schemas, metrics and reports available to the authenticated account. It does not execute SQL, reports or metric queries. Authenticate with an API key and send `Stripe-Version: 2026-10-14.preview` or a later preview version. Discovery requires no specific key permission, and the catalog results depend on the account's existing access. Metric matches require Analytics API preview access. [Discovery and preview access](../../raw/stripe-data-api-search-2026-11-07.md#L5-L27)

### Search catalogs and read ranked matches

Send a natural-language `query` to `POST /v2/data/operations/search`. Optional `catalogs` selects `schemas`, `metrics`, `reports` or a combination. Omit it to search all three. The one-page response defaults to five matches and accepts a `limit` of 1–20. Use `relevance_score` to compare matches within the response. A recognized analytics topic can add `context`, which is otherwise null. Empty matches leave open whether relevant data exists because account access can exclude resources. [Search request and relative ranking](../../raw/stripe-data-api-search-2026-11-07.md#L23-L46) · [Optional topic context](../../raw/stripe-data-api-search-2026-11-07.md#L87) · [Empty matches and retrieval scope](../../raw/stripe-data-api-search-2026-11-07.md#L107-L109)

### Choose a separate execution API

Use a match's retrieval URL when provided. Metric matches have no retrieval URL. For a schema, the execution identifier is the table name to use in SQL. Run SQL with Query Runs and `data_queries_read`, metrics with Analytics API and `data_metrics_read`, and report templates with Reports v2 and `data_reports_read`. The execution spec identifies the follow-up API. Build the request with that API's documented contract and permissions. Likewise, MCP's `stripe_discovery` needs no specific permission, while its separate execution tools require their APIs' permissions. [Follow-up workflow and permissions](../../raw/stripe-data-api-search-2026-11-07.md#L89-L105)

## Related Pages

- [[source-stripe-data-api#November 2026 Stripe Data API overview|Queries and Reports API overview]]
- [[source-stripe-data-api-schemas#November 2026 Data API schema discovery|Schema discovery]]
- [[source-stripe-data-api-query-runs#November 2026 ad-hoc Data API Query Runs|Ad-hoc SQL Query Runs]]
- [[source-stripe-data-analytics#November 2026 Analytics API|Analytics API for metrics]]
- [[source-stripe-data-api-reports#November 2026 Data API Reports v2|Reports v2]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-api-search-2026-12-29|December 29, 2026 · Search data resources]]

- [[raw/stripe-data-api-search-2026-11-07|November 7, 2026 Stripe Data API resource search]]
