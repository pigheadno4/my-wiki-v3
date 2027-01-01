---
title: "Stripe — Filter controls for table rows"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/filter-controls"
raw_files:
  - "stripe-stripe-apps-patterns-filter-controls-2026-12-29.md"
  - "stripe-stripe-apps-patterns-filter-controls-2026-11-07.md"
tags: [stripe, apps-ui]
---

## December 29, 2026 · Filter controls

Use the built-in `ListPage` filter menu for a full-page Stripe Apps list. For a `DataTable` within another layout, build a filter bar above the table with one `Chip` per filterable attribute.

- Start with a new or existing app, install the latest Stripe Apps CLI plugin and review the UI components.
- `Chip` has no built-in popover. Wrap only the suggested chip in a `Link` to open a `Menu`. Render the active chip separately so `onClose` clears the selection without reopening the menu. `Menu` accepts only `MenuItem` and `MenuGroup` children. Use dedicated fields for date ranges or checkbox-based multi-select.
- Show **Clear filters** at the end of the bar only when a filter is active. Filter the data before passing it as `items` to `DataTable` to keep pagination and row counts accurate.

The November 7, 2026 guide described filtering table rows with `Chip` (L7–9, L17–22). The December 29, 2026 guide adds a layout decision and directs full-page lists to the built-in `ListPage` menu (L7–9, L17–19). The prerequisites, chip rendering rules, filtering order and menu limits stayed the same (November 7 L11–15, L24–29, L85–89, L149–153 and December 29 L11–15, L28–33, L89–93, L153–157).

Evidence — [[raw/stripe-stripe-apps-patterns-filter-controls-2026-12-29|Filter controls, December 29]] · December 29, 2026 L17–19 covers `ListPage` filter references, L64–86 shows separate chip render paths, L89–104 and L129–140 show filtering and clearing, and L153–157 lists component limits.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Stripe Apps guide described how to use `Chip` components to filter `DataTable` rows by attributes such as status or tier.

## Key takeaways and detail locators

- The guide called for a new or existing app, the latest Stripe Apps CLI plugin and familiarity with the UI components (L11–15).
- Each chip represented one attribute. Because `Chip` had no built-in popover, the suggested state used a plus symbol and a `Link` to open a `Menu`. The active state displayed the selected value and used `onClose` to clear it. The guide required separate render paths because wrapping an active chip in a `Link` fired both events simultaneously, clearing the filter and reopening the menu (L20–29, L60–82, L149–152).
- The guide placed the filter bar above the table and showed **Clear filters** at the end only when at least one filter was active. It recommended filtering the source data before passing it as `items` to preserve accurate pagination and row counts. The example combined tier and status conditions with logical AND (L85–100, L125–136).
- `Menu` accepted only `MenuItem` and `MenuGroup` children. The guide recommended dedicated fields for date ranges or checkbox-based multi-select. The `app-sdk-version=9` query parameter appeared on the `DateRangePicker` reference link and did not establish a version requirement for the filter pattern (L153).

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-patterns-filter-controls-2026-12-29|December 29, 2026 · Filter controls]]

- [[raw/stripe-stripe-apps-patterns-filter-controls-2026-11-07|stripe-apps/patterns/filter-controls · 2026-11-07]]
