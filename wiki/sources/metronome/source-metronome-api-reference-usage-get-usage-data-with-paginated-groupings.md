---
title: "Metronome API: Get Usage Data with Paginated Groupings"
type: source
date_ingested: 2026-08-31
date_updated: 2026-12-29
canonical_url: "https://docs.metronome.com/api-reference/usage/get-usage-data-with-paginated-groupings"
original_format: webpage
raw_files:
  - "metronome/api-reference/usage/get-usage-data-with-paginated-groupings-2026-12-29.md"
  - "metronome/api-reference/usage/get-usage-data-with-paginated-groupings-2026-07-13.md"
tags: [metronome, api, usage, billable-metrics, grouping, pagination]
---

## December 29, 2026 · Get usage data with paginated groupings

For `POST /v1/usage/groups`, add the lengths of all arrays in `group_filters` and keep the total at or below 200 values per request. Metronome documents rejection above 200 when it enforces the limit.

- The endpoint retrieves aggregated usage for one customer and billable metric. A supplied JSON payload requires `customer_id`, `billable_metric_id` and `window_size`. OpenAPI leaves the enclosing body’s requiredness unspecified.
- The guide requires both `group_key` and `group_filters` for compound grouping and recommends both for all new integrations. For streaming metrics, use a simple or compound key defined on the billable metric. Supply every key in the compound definition.
- Each key in `group_filters` must appear in `group_key`. Within `group_filters`, omit a dimension’s key or give it an empty array to include all values for that dimension.
- Deprecated `group_by` supports one key, accepts up to 200 entries in `values` and cannot be combined with `group_key`.
- Align `starting_on` and `ending_before` to UTC midnight. Set `ending_before` at least one day after `starting_on`. Choose `hour` or `day` for hourly or daily windows, or `none` for the whole period.
- The optional query parameter `limit` accepts 1–100 results per page. For compound grouping with two or more keys, the guide gives 100 as both the default and maximum page size. Pass the returned cursor as the `next_page` query parameter to request the next page.

> [!warning] Contradiction
> The field overview lists `next_page` among aggregate fields. The HTTP `200` schema and both examples place the required, nullable cursor at the top level beside `data` (lines 38–45 and 260–318).
>
> The guide allows null group values when events lack a grouping property. The aggregate schema declares string values in the optional `group` map without marking them nullable. It requires the deprecated, nullable `group_key` and `group_value` fields and directs readers to `group` (lines 53 and 404–444).

On 2026-07-13, the guide described filtering without specifying a combined value cap and gave a default and maximum limit of 100 for compound grouping (lines 39–45 and 458–470). On 2026-12-29, it specifies 200 entries across all `group_filters` arrays, qualifies rejection by enforcement and identifies the existing compound limit of 100 as a response page size (lines 47–53 and 473–488). Both captures require `group_key` and `group_filters` for compound grouping and recommend both for all new integrations (2026-07-13 lines 18–28 and 2026-12-29 lines 26–36).

The 2026-07-13 payload schema listed date-time bounds and a `current_period` option with error conditions (lines 352–357 and 379–388). The 2026-12-29 schema specifies UTC-midnight bounds at least one day apart, omits `current_period` and documents a 200-value cap for deprecated `group_by.values` (lines 368–403). The capture leaves runtime handling of `current_period` unresolved.

Evidence — [[raw/metronome/api-reference/usage/get-usage-data-with-paginated-groupings-2026-12-29|Get usage data with paginated groupings, December 29]] · 2026-12-29 lines 26–53 cover compound grouping, filtering and page size. OpenAPI lines 218–259 cover the request and examples, 260–336 the response envelope and query parameters, 338–403 the payload and time bounds, and 404–494 the aggregate, `GroupKey` and `GroupFilter` schemas.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

Bearer-authenticated `POST /v1/usage/groups` retrieves aggregated usage for one customer and billable metric, divided into requested time windows and simple or compound metric dimensions. It is a post-metric usage-analysis read for dimensional exploration and merchant-built dashboards; it does not return raw submitted events, prices, costs, invoice state, or a durable dashboard resource.

## Query-critical facts

- Within a supplied JSON payload, UUID `customer_id`, UUID `billable_metric_id`, and `window_size` are required. The enclosing OpenAPI `requestBody` is not marked required, so omitted-body behavior is not established.
- `window_size` accepts documented case variants of `hour`, `day`, and `none`. Hour and day segment the selected period into hourly or daily windows; none uses one full-period time window, without establishing that grouping yields only one response row. Optional `starting_on` and `ending_before` date-time fields select the period. Alternatively, `current_period: true` requests the current billing period and returns an error when the customer is uncontracted or when `starting_on` and `ending_before` are specified together. The examples cover day windows only, not a `none` response or `current_period` request.
- `group_key` is an array supporting one or multiple dimensions. For streaming metrics it must match a complete simple or compound group-key definition on the billable metric; partial compound combinations are unsupported, and `group_key` cannot be combined with deprecated single-key `group_by`.
- `group_filters` maps dimensions to accepted values. Every filter key must occur in `group_key`; omitting a dimension or giving it an empty array includes all values for that dimension.
- Optional query `limit` accepts 1 through 100 and query `next_page` supplies the continuation cursor. HTTP `200` requires a top-level `data` array plus nullable top-level `next_page`; the separate [[source-metronome-api-reference-pagination|pagination authority]] says complete traversal repeats with the returned cursor until `next_page` is null.
- Each aggregate represents one `starting_on`/`ending_before` window, one grouped dimension map, and a nullable numeric usage `value`. Deprecated required-but-nullable `group_key` and `group_value` fields remain in the aggregate schema for single-key compatibility.

## Material boundaries

- The narrative calls the result an array of `PagedUsageAggregate` objects containing `next_page`, but the response schema and both examples place `next_page` once at the top level beside `data`. Clients should follow the schema/example envelope rather than look for a cursor on each aggregate.
- The prose says group values can be null when events lack the group property, while the `group` map schema permits string values and does not mark them nullable; `group` is also omitted from the aggregate required array. Preserve this documentation conflict instead of assuming a closed parser contract.
- For compound grouping, the prose states that the default and maximum limit are 100; the endpoint query schema encodes only a 1-to-100 range and no default. The separate pagination authority supplies general traversal guidance but does not create an endpoint default.
- The current [[source-metronome-guides-implement-metronome-core-concepts-non-monotonically-increasing-metrics|non-monotonically increasing metric authority]] qualifies this endpoint for `LATEST` metrics only: usage reads return the absolute latest reported value within each requested window, whereas invoice breakdowns return incremental quantity and associated cost for each window. This distinction does not define other aggregation types or establish pricing, invoice equality, freshness, or accounting completeness; endpoint request and response shape remains with this API reference, while metric calculation remains with the guide.
- Under the separate API-wide [[source-metronome-api-reference-idempotency|idempotency authority]], a result is persisted only after a provided-key request begins execution, meaning it has passed validation and does not conflict with another concurrent request. After that admission and persistence, identical parameters under the same `Idempotency-Key` replay the original result. Advancing query `next_page` changes parameters, so using that same key returns HTTP `409 Conflict`. Validation failures and pre-execution concurrent-request conflicts are not established cached results. Replay is not a fresh usage calculation or a stable pagination snapshot, and this endpoint adds no cursor lifetime, cross-page snapshot, no-key or different-key policy, read-after-write timing, endpoint-specific recovery, ordering, total count, duplicate-or-skip, retention, as-of, or freshness guarantee.
- The endpoint reads aggregated event data after customer and billable-metric matching. It does not establish raw-event acceptance, transaction-ID deduplication, matching success, ingest recovery, pricing, invoice reconciliation, accounting completeness, dashboard refresh behavior, or authorization beyond bearer authentication.

## Raw-detail coverage map

| Raw detail category | Exact raw coverage |
| --- | --- |
| Operation and request identity | Production server, bearer security, `POST /v1/usage/groups`, operation ID, query parameters, unmarked request-body requiredness, and payload-required customer, metric, and window properties |
| Time-window selection and examples | Hour, day, and none casing variants; hourly/daily segmentation; one full-period window for none without response-row cardinality inference; explicit date-time bounds; exact `current_period` error wording for an uncontracted customer or jointly specified bounds; and day-only request/response examples with no none-window response example |
| Grouping and filtering | Deprecated single-key `group_by`; simple and complete compound `group_key`; streaming-metric key identity; partial-compound exclusion; filter-map shape; member-key requirement; omitted and empty-filter behavior; and simple/compound examples |
| Results and documentation conflicts | Aggregate required fields, nullable value, deprecated nullable single-key fields, optional group map, narrative-versus-schema group nullability, and narrative-versus-schema cursor placement |
| Pagination and replay boundaries | Endpoint query `limit` range and `next_page`, required nullable response cursor, compound-only narrative default wording, repeat-until-null route to the pagination authority, API-wide execution-admission prerequisite, same-key persisted-result replay and changed-parameter conflict route, validation-failure and pre-execution concurrent-conflict cache boundary, and endpoint-local ordering, snapshot, freshness, and recovery unknowns |
| Cross-surface calculation and ingest boundaries | `LATEST` absolute usage-window values versus incremental invoice-breakdown quantity and cost in the dedicated metric guide, plus aggregated post-metric reads versus raw-event submission, deduplication, matching, and recovery in dedicated ingestion authorities |

## Related

- Company: [[metronome]]
- Primary concepts: [[metronome-billable-metrics]], [[metronome-reporting-and-analytics]], [[metronome-usage-based-billing]], [[metronome-event-ingestion]], [[metronome-api-idempotency]]
- Related sources: [[source-metronome-api-reference-idempotency]], [[source-metronome-api-reference-pagination]], [[source-metronome-guides-implement-metronome-core-concepts-non-monotonically-increasing-metrics]]

## Raw Sources

- [[raw/metronome/api-reference/usage/get-usage-data-with-paginated-groupings-2026-12-29|December 29, 2026 · Get usage data with paginated groupings]]

- [[raw/metronome/api-reference/usage/get-usage-data-with-paginated-groupings-2026-07-13|2026-07-13 snapshot - complete dimensional usage query, grouping, time-window, response, and pagination reference]]
