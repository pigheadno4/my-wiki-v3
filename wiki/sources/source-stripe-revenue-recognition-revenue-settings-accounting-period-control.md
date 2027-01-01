---
title: "Stripe — Revenue Recognition accounting period control"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/revenue-settings/accounting-period-control"
raw_files:
  - "stripe-revenue-recognition-revenue-settings-accounting-period-control-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 guide described how Revenue Recognition users could choose an accounting calendar, control when books closed and reopen past periods to apply adjustments without creating corrections in the current period.

## Key takeaways and detail locators

- The guide identified calendar months as the default. A 4-4-5 calendar divided each quarter into periods of four, four and five weeks. The change took effect on a required start date, leaving earlier periods monthly. Stripe added an extra week to the last period every sixth year. (L9, L25–33, L61)
- The calendar selection instructions also called the default `automatic`, although the calendar table listed only calendar month and 4-4-5. The separate closing control explicitly defaulted to automatic month-end closing. The guide did not explain how automatic closing aligned with 4-4-5 periods. (L21–26, L41–46, L61)
- In manual mode, users could select a latest closed period from the past 24 months or choose `no closed accounting periods`. Selecting a period closed it and all earlier periods and opened every later period. In the February 2025 example, March 2025 onward remained open. (L48–55)
- Reopening past periods allowed adjustments without current-period corrections. The onboarding example used manual mode with no closed periods so rule changes went into the original periods. Users could open periods after setting rules, but if corrections were needed, they had to close the period before setting any rules. (L13, L63, L69–73)
- Period adjustments took up to 24 hours. Once complete, the setting appeared in Dashboard monthly summary charts and CSV-only reports. (L75)

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-revenue-settings-accounting-period-control-2026-11-07|revenue-recognition/revenue-settings/accounting-period-control · 2026-11-07]]
