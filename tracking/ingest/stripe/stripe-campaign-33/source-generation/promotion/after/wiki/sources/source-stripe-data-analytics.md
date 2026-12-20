---
title: "November 2026 Stripe Analytics API"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/analytics"
raw_files:
  - "stripe-data-analytics-2026-11-07.md"
tags: [stripe, analytics, financial-reporting, api-v2]
---

## November 2026 Analytics API

The November 7, 2026 [[stripe|Stripe]] preview guide describes the Analytics API as synchronous JSON access to Stripe-defined metrics such as MRR, ARR and usage revenue. The guide distinguishes this interface from asynchronous prebuilt Reports CSV exports and asynchronous SQL Query Runs. Send JSON to `POST /v2/data/analytics/metric_query` with a `Stripe-Version` header and an API key with **Data > Metrics > Read**. The request and SDK examples pin `2026-04-22.preview`. The Stripe MCP `execute_analytics` tool calls the same endpoint. [Product and preview scope](../../raw/stripe-data-analytics-2026-11-07.md#L5-L26) · [Permission and REST example](../../raw/stripe-data-analytics-2026-11-07.md#L110-L149) · [MCP and SDK examples](../../raw/stripe-data-analytics-2026-11-07.md#L209-L234)

### Select metrics, filters and time boundaries

- Use one namespace in each query and select filters or grouping dimensions supported by its metrics. Metric IDs differ between live and sandbox mode. Common names work in both modes and move to a new ID when a definition changes with its API version, while prior definitions remain accessible by ID. If you provide both ID and name, they must match. Monetary results use minor units and percentage results use basis points. [Metric IDs, units and namespaces](../../raw/stripe-data-analytics-2026-11-07.md#L31-L45) · [Sandbox and version behavior](../../raw/stripe-data-analytics-2026-11-07.md#L98-L108)
- The time span is up to 92 days for day granularity and 397 days for week granularity. The guide lists no fixed span limit for month and year. Non-day granularities snap both endpoints to bucket boundaries, and weeks run Sunday through Saturday. [Granularity and time bounds](../../raw/stripe-data-analytics-2026-11-07.md#L47-L57)

### Read gap-filled results and limits

Empty buckets get zero rows for known groups. An ungrouped query with no underlying data yields one zero-valued row per bucket. A grouped query with no returned groups yields an empty response. The longer MRR example prints three result rows, while the explicit gap-fill rules and examples document the empty-bucket and empty-group behavior. [Gap-fill rules](../../raw/stripe-data-analytics-2026-11-07.md#L59-L96) · [MRR response fixture](../../raw/stripe-data-analytics-2026-11-07.md#L152-L207)

The API sorts by timestamp and then by group dimension values before applying `limit`. Pagination URL fields are always null. The error table allows at most one grouping dimension, two filter dimensions, ten values per filter and 1,000 rows for `limit`. It distinguishes missing or live-only metrics (404), missing key permission (403), invalid usage, values or ranges (400), and query-level and per-metric rate or concurrency limits (429). The capture leaves numerical rate and concurrency quotas unspecified. [Pagination and errors](../../raw/stripe-data-analytics-2026-11-07.md#L274-L290)

## Related Pages

- [[source-stripe-data-analytics-supported-metrics#November 2026 supported Analytics API metrics|Supported metrics, dimensions and units]]
- [[source-stripe-data-api-query-runs#November 2026 ad-hoc Data API Query Runs|Asynchronous SQL Query Runs]]
- [[source-stripe-data-api-reports#November 2026 Data API Reports v2|Asynchronous Data API Reports v2]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-analytics-2026-11-07|November 7, 2026 Stripe Analytics API]]
