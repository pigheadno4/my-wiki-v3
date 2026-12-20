---
title: "November 2026 Connect embedded reporting chart"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/reporting-chart"
raw_files:
  - "stripe-connect-supported-embedded-components-reporting-chart-2026-11-07.md"
tags: [stripe, connect, embedded-components, reporting]
---

## November 2026 Connect embedded reporting chart

The [[stripe|Stripe]] component shows a connected account's Net Volume or Gross Volume chart in its default currency, converting other currencies for display. Enable `components.reporting_chart` in the connected account's Account Session, then mount `reporting-chart` with ConnectJS. The required report name is `net_volume` or `gross_volume`. The demo differs from production. Its production example for Custom accounts without Stripe Dashboard access needs no user authentication. [Currency, demo and session setup](../../raw/stripe-connect-supported-embedded-components-reporting-chart-2026-11-07.md#L5-L24) · [Report name and client setup](../../raw/stripe-connect-supported-embedded-components-reporting-chart-2026-11-07.md#L32-L52)

The optional `intervalStart` and `intervalEnd` accept JavaScript `Date` objects and default to the account's first and last points for the selected report. Sparse data can start later or end earlier than the requested timestamps. Set day, week or month granularity. The chart groups in UTC and defaults to less granular data for longer ranges. Construct dates with `new Date(Date.UTC(year, monthIndex, day))` when selecting UTC calendar days, since local times can land on a different UTC date. Optional CSS height has a 200 px minimum. The chart fills available width and sizes proportionally when height is omitted. The capture supplies no volume formula, FX rate or exact interval inclusivity. [UTC and sizing](../../raw/stripe-connect-supported-embedded-components-reporting-chart-2026-11-07.md#L26-L30) · [JavaScript and React properties](../../raw/stripe-connect-supported-embedded-components-reporting-chart-2026-11-07.md#L48-L66)

## Related Pages

- [[source-stripe-api-account-sessions#Session lifecycle]]
- [[source-stripe-connect-dashboard-understand-your-connect-business#Performance metrics and coverage]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-reporting-chart-2026-11-07|Connect embedded Reporting chart]]
