---
title: "Stripe — Chart layout for Stripe Apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/chart-layout"
raw_files:
  - "stripe-stripe-apps-patterns-chart-layout-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 Stripe Apps guide described how to choose, size and arrange next-generation charts in Dashboard apps, pair them with summary metrics and prioritize feedback as data loads.

## Key takeaways and detail locators

- The guide required an existing or newly created app and `@stripe/ui-extension-sdk` 9.2.0 or later for its chart patterns. It used `@stripe/ui-extension-sdk/ui/next` for the data-driven chart API. The older `@stripe/ui-extension-sdk/ui` chart API lacked forecasting, comparison periods and automatic variant rendering. (L13–20)
- The guide recommended line charts for trends, zero-based bars for comparing totals, meters for a single proportional breakdown and sparklines for compact trends beside a KPI. It suggested stacked bars for proportions that change over time. (L34–41)
- Charts filled their containers and did not accept a `height` prop. The guide recommended fixed-height `Box` wrappers for line and bar charts, starting at 180 px for overview modules and 320 px for featured charts. `MeterChart` sized itself without a wrapper. (L45–66, L84–88)
- The general sizing advice named only `MeterChart` as an exception, but the sizing table also said an inline `SparkLineChart` needed no explicit height. The KPI example used boxes 24 px high and 80 px wide. (L27, L66, L185–193)
- `PageModule` had to be a direct child of `OverviewPage` or `DetailPage`, with the horizontal stack inside the module. The guide recommended fractional widths to account for gaps, equal heights for related charts and at most three charts per row because readability suffered below roughly 200 px per chart. (L28, L103–125, L129–135, L155)
- The full-page example used `OverviewPage` with the `stripe.dashboard.fullpage` viewport to arrange charts in primary and secondary columns. The chart prerequisite of 9.2.0 was separate from the UI development guide’s 9.2.1 minimum for full-page apps. (L16, L226–257)
- The guide recommended checking for loading first, then error, then empty data, and finally rendering the populated chart. It advised keeping the container height constant across all four states to prevent layout shifts. (L259–287)

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-patterns-chart-layout-2026-11-07|stripe-apps/patterns/chart-layout · 2026-11-07]]
