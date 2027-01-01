---
title: "Stripe — Analyze and Query Meter Usage"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based/analytics"
raw_files:
  - "stripe-billing-subscriptions-usage-based-analytics-2026-11-07.md"
tags: [stripe, billing, meters, usage-analytics, public-preview]
---

## Public-preview Meter Usage Analytics API

The November 7, 2026 [[stripe|Stripe]] guide describes a request-access **public preview** for querying aggregated customer meter usage and building reports or dashboards. `GET /v1/billing/analytics/meter_usage` queries a customer over a time interval. This endpoint reads usage analytics. The capture does not establish invoice inclusion, final billing totals or access for a given account (raw lines 7–29 and 31–43).

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-scope-your-migration#Meter dimensions and analytics access]] — The same-date migration scoping guide calls this API private preview. The Analytics guide describes a request-access public preview. The captures leave individual access unresolved.

## Query windows, dimensions and tenants

The guide illustrates `starts_at`, `ends_at`, `customer` and `meters[].meter`. It shows `value_grouping_window=day` and a timezone in the single-meter example. Use `dimension_group_by_keys` for groupings such as model and tier, `dimension_filters` for filters such as premium tier or region, and `tenant_filters` for a tenant attribute. A request can include multiple meters with different filters or grouping keys. The tenant example’s introductory sentence repeats the dimension description, but its actual request shows a tenant filter by `user_id` (raw lines 25–93).

## Freshness, limits and result compatibility

The endpoint’s own account-level limit is **100 requests per second** and returns HTTP `429` when exceeded. Usage may lag, so use `data_refreshed_at` to interpret freshness. The guide truncates event timestamps to 15-minute boundaries, for example `08:42:15` to `08:30:00` (raw lines 230–242).

The size section lists a maximum of five `meters`, two dimension grouping keys, ten dimension filters, and three tenant filters. Its introductory wording calls them per-meter limits, while the five-meter entry counts meters; the capture leaves the intended scope of that entry imprecise (raw lines 244–259).

> [!warning] Contradiction
> The response fixture uses `starts_at`, `ends_at`, `value`, `meter` and `dimensions`. The sample chart backend instead reads `bucket_start_time` and `bucket_value`. The `invalid_time_range` example also refers to `start_time` and `end_time`, whereas the requests use `starts_at` and `ends_at`. The guide links a separate `2025-09-30.preview` parameter change, but the shown requests omit a version header and do not establish a compatible mapping (raw lines 29, 35–43, 110–173 and 261–273).

- [[raw/stripe-changelog-clover-2025-09-30-update-meter-usage-fields-2026-11-07]] — Dated changelog referenced by the guide for Meter Usage Analytics field compatibility.

## Related Pages

- [[stripe-usage-based-billing#Monitoring and Alerts]] — usage visibility and alerts.
- [[stripe-billing-analytics#Usage metrics]] — separate Billing Analytics Dashboard metrics.
- [[source-stripe-api-billing-meter-event-summary-list]] — separate Meter Event Summary retrieval.
- [[source-stripe-usage-based-billing-recording-usage]] — Meter Event ingestion guidance.

## Raw Sources

- [[raw/stripe-billing-subscriptions-usage-based-analytics-2026-11-07|Stripe guide captured November 7, 2026]]
