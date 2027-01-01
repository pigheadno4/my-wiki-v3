---
title: "Stripe — Analyze and Query Meter Usage"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based/analytics"
raw_files:
  - "stripe-billing-subscriptions-usage-based-analytics-2026-12-29.md"
  - "stripe-changelog-clover-2025-11-17-meter-usage-tenant-dimension-filters-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-update-meter-usage-fields-2026-11-07.md"
  - "stripe-billing-subscriptions-usage-based-analytics-2026-11-07.md"
tags: [stripe, billing, meters, usage-analytics, public-preview]
---

## December 29, 2026 · Analyze and query meter usage

Developers upgrading Stripe’s Meter Usage Analytics API to `2025-09-30.preview` must update field names and handle paginated results. The request-access public preview lets developers query aggregated customer usage over time across one or more meters for reports and dashboards.

- Query `GET /v1/billing/analytics/meter_usage` with `starts_at`, `ends_at`, `customer` and `meters[].meter`. Read `rows.data` and use `refreshed_at` to assess possible delays. The chart example shows `livemode` false and `rows.has_more` false, so it does not demonstrate fetching another page.
- The separate account limit is 100 requests per second, with HTTP `429` on excess. Analytics truncates event timestamps to 15-minute boundaries. The guide lists two grouping keys, ten dimension filters and three tenant filters per meter. It also lists five `meters` under the same per-meter heading, leaving that limit’s scope unclear.

On November 7, 2026, the guide linked the preview changes but showed top-level `data`, chart code reading `bucket_start_time` and `bucket_value`, and freshness guidance naming `data_refreshed_at` (lines 29, 114–123, 161–172, 242). On December 29, 2026, it explicitly requires migration when upgrading to `2025-09-30.preview` and aligns the example and guidance on `rows.data`, `starts_at`, `value` and `refreshed_at` (lines 29–31, 116–133, 175–186, 256). Both captures already used `starts_at`, `ends_at` and `meters[].meter` in requests (November lines 35–43, December lines 37–45).

Evidence — [[raw/stripe-billing-subscriptions-usage-based-analytics-2026-12-29|Analyze and query meter usage, December 29]] · December 29, 2026 lines 9–31, 33–95, 116–133, 175–186, 244–273 and 275–287.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Public-preview Meter Usage Analytics API

The November 7, 2026 [[stripe|Stripe]] guide describes a request-access **public preview** for querying aggregated customer meter usage and building reports or dashboards. `GET /v1/billing/analytics/meter_usage` queries a customer over a time interval. This endpoint reads usage analytics. The capture does not establish invoice inclusion, final billing totals or access for a given account (raw lines 7–29 and 31–43).

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-scope-your-migration#Meter dimensions and analytics access]] — The same-date migration scoping guide calls this API private preview. The Analytics guide describes a request-access public preview. The captures leave individual access unresolved.

- [[source-stripe-data-analytics-supported-metrics#November 2026 supported Analytics API metrics]] — Dated Analytics API metrics, grouping fields and source grain.

## Query windows, dimensions and tenants

The guide illustrates `starts_at`, `ends_at`, `customer` and `meters[].meter`. It shows `value_grouping_window=day` and a timezone in the single-meter example. Use `dimension_group_by_keys` for groupings such as model and tier, `dimension_filters` for filters such as premium tier or region, and `tenant_filters` for a tenant attribute. A request can include multiple meters with different filters or grouping keys. The tenant example’s introductory sentence repeats the dimension description, but its actual request shows a tenant filter by `user_id` (raw lines 25–93).

The November 2026 guide's cURL fixtures show single keyed values such as `meters[0][dimension_filters][tier]=premium`, `meters[0][tenant_filters][user_id]=…` and `meters[1][dimension_filters][region]=us-east`. The fixtures omit a `Stripe-Version` header. They show the guide’s query shape, with no evidence that it serializes the arrays required in the separately dated preview below or works on that preview. (November 2026 guide lines 50–75 and 81–94.)

### November 2025 preview Meter Usage tenant and dimension filters

The November 17, 2025 preview changes `tenant_filters` and `dimension_filters` from single strings to string arrays in the Retrieve request, according to the changelog prose. It says scalar inputs produce validation errors and directs callers to wrap a single value in an array. The release describes multiple tenants or dimension values in one call without specifying nested REST array encoding, match logic, combined-filter semantics, validation status or error code. (November changelog lines 9–19.)

The REST row names only `Billing.Analytics.MeterUsage#retrieve.meters[].dimension_filters` and repeats `string → array(string)` twice. Each SDK row similarly names only its dimension-filter binding, so the prose supplies the tenant-filter scope. The opening field links use `/api/billing/analytics/meter-usage/retrieves.md`; the Impact link uses `/api/billing/meter_usage/create.md`. The note describes retrieval, and the direct REST upgrade uses `Stripe-Version: 2025-11-17.preview`. See [[source-stripe-api-changelog#Named release families and preview companions|preview changelog navigation]] and [[stripe-usage-based-billing#Monitoring and Alerts|monitoring and alerts]]. (Lines 9, 19 and 23–80.)

## Freshness, limits and result compatibility

The endpoint’s own account-level limit is **100 requests per second** and returns HTTP `429` when exceeded. Usage may lag, so use `data_refreshed_at` to interpret freshness. The guide truncates event timestamps to 15-minute boundaries, for example `08:42:15` to `08:30:00` (raw lines 230–242).

That freshness advice is the November guide’s prose. It calls the field `data_refreshed_at`, while the September preview calls it `refreshed_at` (November raw line 242 and September changelog raw lines 23 and 48–49).

The size section lists a maximum of five `meters`, two dimension grouping keys, ten dimension filters, and three tenant filters. Its introductory wording calls them per-meter limits, while the five-meter entry counts meters; the capture leaves the intended scope of that entry imprecise (raw lines 244–259).

> [!warning] Contradiction
> The response fixture uses `starts_at`, `ends_at`, `value`, `meter` and `dimensions`. The sample chart backend instead reads `bucket_start_time` and `bucket_value`. The `invalid_time_range` example also refers to `start_time` and `end_time`, whereas the requests use `starts_at` and `ends_at`. The guide links a separate `2025-09-30.preview` parameter change, but the shown requests omit a version header and do not establish a compatible mapping (raw lines 29, 35–43, 110–173 and 261–273).
>
> The November illustrative result and chart backend both use top-level `data`. The September preview places it under `rows.data` (November raw lines 114–154 and 161–172 and September changelog raw lines 25 and 48–49).

### September 2025 preview Meter Usage result fields

The September 30, 2025 preview paginates aggregated Meter Usage Analytics and changes the Retrieve request and response names. The direct API upgrade uses `Stripe-Version: 2025-09-30.preview`, and the upgrade lists beta SDKs.

| Surface | Previous field | Preview field |
| --- | --- | --- |
| Retrieve request | `start_time`, `end_time` | `starts_at`, `ends_at` |
| Retrieve request | `meters[].meter_id` | `meters[].meter` |
| Response object | `data_refreshed_at` | `refreshed_at` |
| Response object | Top-level `data` | `rows.data`, with pagination details in `rows` |
| Each row in `rows.data` | `bucket_start_time`, `bucket_end_time`, `bucket_value`, `meter_id` | `starts_at`, `ends_at`, `value`, `meter` |

This is the preview’s field map. The November guide above still mixes old and new field names and its examples omit a version header. The changelog gives no cursor names or iteration contract, account access guarantee, or invoice inclusion rule. See the [[source-stripe-api-changelog#Named release families and preview companions|API changelog]] for release navigation.

## Related Pages

- [[stripe-usage-based-billing#Monitoring and Alerts]] — usage visibility and alerts.
- [[stripe-billing-analytics#Usage metrics]] — separate Billing Analytics Dashboard metrics.
- [[source-stripe-api-billing-meter-event-summary-list]] — separate Meter Event Summary retrieval.
- [[source-stripe-usage-based-billing-recording-usage]] — Meter Event ingestion guidance.

## Raw Sources

- [[raw/stripe-billing-subscriptions-usage-based-analytics-2026-12-29|December 29, 2026 · Analyze and query meter usage]]

- [[raw/stripe-changelog-clover-2025-11-17-meter-usage-tenant-dimension-filters-2026-11-07|November 17, 2025 preview Meter Usage tenant and dimension filters changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-update-meter-usage-fields-2026-11-07]] — Dated changelog referenced by the guide for Meter Usage Analytics field compatibility.
- [[raw/stripe-billing-subscriptions-usage-based-analytics-2026-11-07|Stripe guide captured November 7, 2026]]
