---
title: "November 2026 How Stripe Sigma Works in Dashboard"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/how-sigma-works"
raw_files:
  - "stripe-data-how-sigma-works-2026-11-07.md"
tags: [stripe, sigma, dashboard, financial-reporting]
---

## November 2026 how Stripe Sigma works

The November 7, 2026 [[stripe|Stripe]] guide describes Sigma as an interactive, read-only SQL environment in Dashboard for payments, subscriptions, customers, payouts and related data. Queries cannot modify account data or create transactions. The guide says Sigma sandbox queries are free and unlimited and don't count toward charge-based entitlement. That statement is scoped to Dashboard Sigma in sandboxes. [Dashboard and sandbox scope](../../raw/stripe-data-how-sigma-works-2026-11-07.md#L5-L15)

### Compare Sigma templates with Dashboard financial reports

| Setting | Sigma templates | Dashboard financial reports |
| --- | --- | --- |
| Data availability | `data_load_time` is the available-data timestamp. | The month-to-date preset or date picker shows the most recent available day. |
| Time zone | Templates use UTC. | Defaults to local time, with UTC available. |
| Date filter example | January 13 to January 14 includes January 13 only. | The displayed January 13 to January 14 example includes both days. |
| Currency | Templates return all currencies by default. A SQL filter can select one. | The financial report filters to one currency. |
| Metadata | Add metadata separately, for example through the **Metadata to column** template. | Reports can include metadata. |

[Report and template comparison](../../raw/stripe-data-how-sigma-works-2026-11-07.md#L17-L29)

The guide limits Payout Reconciliation reports to users with Automatic payouts enabled and Connect variants to Stripe Connect users. Report templates default to the last complete month with all data available. Copy the template to edit its date intervals. [Availability and template examples](../../raw/stripe-data-how-sigma-works-2026-11-07.md#L31-L42)

### Manage metric groups and subscription access

Dashboard allows up to 20 Sigma reports across all metric groups. Only the author can edit or delete a group. Deleting the group preserves its reports. A metric group without a chart displays the report's row count. If an active Sigma subscription is canceled in settings, access continues through the end of the billing cycle. [Metric groups and cancellation](../../raw/stripe-data-how-sigma-works-2026-11-07.md#L44-L53)

## Related Pages

- [[source-stripe-data-data-freshness#November 2026 Stripe data freshness|Sigma data freshness and load-time examples]]
- [[source-stripe-data-api-query-runs#November 2026 ad-hoc Data API Query Runs|Separate ad-hoc SQL API]]
- [[stripe-sigma-scheduled-query-runs#Related routes|Scheduled Sigma query routes]]
- [[stripe-financial-reporting#Related routes|Dashboard and API financial reporting routes]]

- [[raw/stripe-data-query-data-2026-11-07]] — Dated navigation for querying Stripe data with Sigma.

- [[raw/stripe-data-schema-2026-11-07]] — Stripe data schema navigation and unavailable embedded diagram.

- [[raw/stripe-data-sigma-2026-11-07]] — Stripe Sigma overview and related documentation navigation.

- [[source-stripe-data-sigma-organizations#November 2026 Stripe Sigma for organizations]] — Organization-wide Sigma query selection, attribution and scope.

- [[source-stripe-data-write-queries#November 2026 writing Stripe Sigma queries]] — Sigma authoring, SQL schema and dated query behavior.

## Raw Sources

- [[raw/stripe-data-how-sigma-works-2026-11-07|November 7, 2026 how Stripe Sigma works in Dashboard]]
