---
title: "Stripe — Filter controls for table rows"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/filter-controls"
raw_files:
  - "stripe-stripe-apps-patterns-filter-controls-2026-11-07.md"
tags: [stripe, apps-ui]
---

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

- [[raw/stripe-stripe-apps-patterns-filter-controls-2026-11-07|stripe-apps/patterns/filter-controls · 2026-11-07]]
