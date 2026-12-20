---
title: "November 2026 Stripe Analytics API Supported Metrics"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/analytics/supported-metrics"
raw_files:
  - "stripe-data-analytics-supported-metrics-2026-11-07.md"
tags: [stripe, analytics, metrics, financial-reporting]
---

## November 2026 supported Analytics API metrics

The November 7, 2026 catalog for the [[stripe|Stripe]] [[source-stripe-data-analytics#November 2026 Analytics API|Analytics API]] lists common names, namespaces, live and sandbox IDs, units and supported dimensions. The catalog defaults to day, week, month or year, typically one-hour freshness, and requested or account-default currency and time zone, with the metric-specific exceptions below. The catalog's REST samples pin `2026-10-28.preview`. [Defaults and metric index](../../raw/stripe-data-analytics-supported-metrics-2026-11-07.md#L7-L47) · [Preview sample](../../raw/stripe-data-analytics-supported-metrics-2026-11-07.md#L90-L115)

### Payments and Checkout change grain with product or price

- Without product or price grouping or filtering, Payments volume and average order value measure succeeded payments. Filtering or grouping by `product_id` or `price_id` changes volume to attributed pre-discount line-item value without the succeeded-payment restriction, and changes average order value to average pre-discount line-item amount. A filter alone changes grain. Both metrics refresh daily and use account-default-currency minor units with a null result currency field. `presentment_currency` changes the breakdown. Omit request `currency`. [Payments metrics and examples](../../raw/stripe-data-analytics-supported-metrics-2026-11-07.md#L49-L115)
- Checkout initiated, confirmed and succeeded metrics count a unique session once per returned bucket by default. With a product or price filter or grouping, each matching line item counts. The conversion rate uses succeeded divided by initiated for each returned bucket, in basis points and at the same grain as the underlying counts. Product and price totals cannot recover a unique-session funnel. Summing rates or taking their unweighted mean does not yield the overall conversion rate. These metrics refresh daily and omit request currency. [Checkout counts and conversion](../../raw/stripe-data-analytics-supported-metrics-2026-11-07.md#L117-L171)

### Revenue, trials, usage and Connect

- MRR and ARR include active and past-due subscriptions. The 30-day MRR growth rate is in basis points and returns zero when prior-period MRR is zero. Trial conversion measures conversions out of trials that ended over a rolling 30 days and has no supported dimensions. Both usage metrics exclude `LAST` and `MAX` meters. The catalog dates gross usage revenue coverage from April 2, 2025. [Revenue through trials and usage](../../raw/stripe-data-analytics-supported-metrics-2026-11-07.md#L202-L334)
- `connect_connections.active_connection_count` is the platform-wide closing balance on UTC event days, including history before the query start. Query it alone at day granularity with complete UTC days, starting at `00:00:00Z` and ending at `23:59:59Z` inclusive. It rolls up daily and supports neither filters nor grouping. Avoid summing dates. An eventless day returns zero without carrying forward a prior balance, so that zero leaves the active connection count undetermined. [Connection metric and UTC example](../../raw/stripe-data-analytics-supported-metrics-2026-11-07.md#L372-L397)
- Connect revenue, margin and monetary volumes use the platform's default currency and can take up to 24 hours to reflect a currency change. The payments take rate is payments margin divided by gross Connect pay-in volume, in basis points, with zero returned for zero or null volume. [Connect monetary metrics and take rate](../../raw/stripe-data-analytics-supported-metrics-2026-11-07.md#L400-L458)

### Connected-account support cases

`connect_support_cases.count` excludes cases the platform filed on a connected account's behalf. It requires separate private preview enablement plus `analytics_read` and `support_case_read` on the platform. Access stays within the requesting platform and mode. The common name works in both modes and results identify the mode-specific ID. The series groups by creation time and refreshes daily. `refreshed_at` is the source watermark. [Scope, permissions and timing](../../raw/stripe-data-analytics-supported-metrics-2026-11-07.md#L460-L474) · [Mode-specific IDs](../../raw/stripe-data-analytics-supported-metrics-2026-11-07.md#L544)

Response time, resolution time and satisfaction dimensions give counts per bucket. Total counts include unmeasured cases with null measurement buckets. Filter on every valid value for a dimension to limit its distribution to measured cases. Without grouping, filter on up to two dimensions. With grouping, filter the grouping dimensions and at most one additional dimension, with up to ten values per filter. Grouping can combine remaining values into `Other`, and `limit` caps total result rows. Ungrouped empty time buckets contain zero while an empty grouped result has no groups. The metric accepts no request currency. [Dimensions, unmeasured cases and query behavior](../../raw/stripe-data-analytics-supported-metrics-2026-11-07.md#L476-L544)

## Related Pages

- [[source-stripe-data-analytics#November 2026 Analytics API|Analytics API query behavior]]
- [[source-stripe-billing-analytics#Usage metrics|Dashboard Billing usage metrics]]
- [[source-stripe-billing-subscriptions-usage-based-analytics#Public-preview Meter Usage Analytics API|Public-preview Meter Usage Analytics API]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-analytics-supported-metrics-2026-11-07|November 7, 2026 Stripe Analytics API supported metrics]]
