---
title: "November 2026 Connect embedded reporting chart"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/reporting-chart"
raw_files:
  - "stripe-connect-supported-embedded-components-reporting-chart-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-reporting-chart-2026-11-07.md"
tags: [stripe, connect, embedded-components, reporting]
---

## December 29, 2026 · Reporting chart

Connected accounts can view Net Volume or Gross Volume in their default currency, with amounts in other currencies converted for display. Enable `reporting_chart` in the connected account’s Account Session, initialize ConnectJS and render `reporting-chart` with the required report name `net_volume` or `gross_volume`.

- Use Account Sessions v1 or request access to the v2 private preview. The v2 creation link specifies `2026-11-18.preview`, while the curl example sends `2026-12-16.preview`. The demo differs from live mode. For Custom accounts without Stripe Dashboard access, the guide says production requires no user authentication.
- Optional `Date` bounds default to the report’s first and last data points. Sparse results can start later or end earlier. Use `Date.UTC` for UTC calendar dates. Grouping is by UTC day, week or month, with coarser defaults for longer ranges. Optional height has a `200px` minimum and otherwise defaults to proportional sizing at the available width.

On 2026-11-07 the guide showed only `/v1/account_sessions` (lines 15–24). On 2026-12-29 it retained v1 and added a private-preview v2 path with an access request and a JSON example. Both paths enable `components.reporting_chart` (lines 15–46). The account ID placeholder, JavaScript month literal `08` to `8` and table escaping are example or formatting edits. Required report choices, UTC grouping, optional bounds and sizing stayed the same (2026-11-07 lines 26–66, 2026-12-29 lines 48–88).

Evidence — [[raw/stripe-connect-supported-embedded-components-reporting-chart-2026-12-29|Reporting chart, December 29]] · 2026-12-29 lines 9–13 for currency and demo scope, 15–46 for Account Sessions v1 and v2, 48–88 for ConnectJS rendering and JavaScript and React options.

Related — [[stripe]] · [[stripe-connect-embedded-components]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect embedded reporting chart

The [[stripe|Stripe]] component shows a connected account's Net Volume or Gross Volume chart in its default currency, converting other currencies for display. Enable `components.reporting_chart` in the connected account's Account Session, then mount `reporting-chart` with ConnectJS. The required report name is `net_volume` or `gross_volume`. The demo differs from production. Its production example for Custom accounts without Stripe Dashboard access needs no user authentication. [Currency, demo and session setup](../../raw/stripe-connect-supported-embedded-components-reporting-chart-2026-11-07.md#L5-L24) · [Report name and client setup](../../raw/stripe-connect-supported-embedded-components-reporting-chart-2026-11-07.md#L32-L52)

The optional `intervalStart` and `intervalEnd` accept JavaScript `Date` objects and default to the account's first and last points for the selected report. Sparse data can start later or end earlier than the requested timestamps. Set day, week or month granularity. The chart groups in UTC and defaults to less granular data for longer ranges. Construct dates with `new Date(Date.UTC(year, monthIndex, day))` when selecting UTC calendar days, since local times can land on a different UTC date. Optional CSS height has a 200 px minimum. The chart fills available width and sizes proportionally when height is omitted. The capture supplies no volume formula, FX rate or exact interval inclusivity. [UTC and sizing](../../raw/stripe-connect-supported-embedded-components-reporting-chart-2026-11-07.md#L26-L30) · [JavaScript and React properties](../../raw/stripe-connect-supported-embedded-components-reporting-chart-2026-11-07.md#L48-L66)

## Related Pages

- [[source-stripe-api-account-sessions#Session lifecycle]]
- [[source-stripe-connect-dashboard-understand-your-connect-business#Performance metrics and coverage]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-reporting-chart-2026-12-29|December 29, 2026 · Reporting chart]]

- [[raw/stripe-connect-supported-embedded-components-reporting-chart-2026-11-07|Connect embedded Reporting chart]]
