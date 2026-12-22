---
title: "Stripe — Review Revenue Recognition activity"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/activity-logs"
raw_files:
  - "stripe-revenue-recognition-activity-logs-2026-11-07.md"
tags: [stripe, revenue-recognition-reports]
---

## Overview

The November 7, 2026 guide described how to investigate Revenue Recognition configuration changes and data imports in the Dashboard, identify who or what initiated them, and export the activity history as a CSV. Coverage began in October 2026, with no backfill of earlier activity.

## Key takeaways and detail locators

- Recorded categories included settings, rules, general ledger accounts, bulk account mappings, standalone selling prices and data imports (L44–53).
- The activity list showed the action, category, user email or Stripe support when applicable, and occurrence time in the account’s time zone. Selecting an action could reveal its source, activity ID and affected resource ID when available (L15–28).
- Filters covered date, category and who made the change. Users could select a team member by email or Stripe support (L30–32).
- CSV exports retained the applied filters and included up to 5,000 entries. Users could choose the date range and columns. Exports used the Dashboard language and account’s time zone. Default and optional columns are listed at L40 (L34–42).
- Activity entries typically appeared almost immediately but could take up to one hour. Their timestamps reflected when the activity occurred. Reports followed a separate schedule. For example, rule or chart of accounts mapping changes could take up to 24 hours to appear in historical report data (L55–59).

## Related

- [[stripe]]
- [[stripe-revenue-recognition-reports]]

## Raw Sources

- [[raw/stripe-revenue-recognition-activity-logs-2026-11-07|revenue-recognition/activity-logs · 2026-11-07]]
