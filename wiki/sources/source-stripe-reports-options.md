---
title: "Stripe — Financial report configuration options"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/options"
raw_files:
  - "stripe-reports-options-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## Overview

The November 7, 2026 guide described Dashboard financial report filters, download timing, Connect account visibility and recurring report schedules.

## Key takeaways and detail locators

- Reports defaulted to the prior month. Previous months, the current month to date and custom ranges were available. Both boundary dates were inclusive. Choosing the account time zone or UTC affected filtering and how dates and times appeared in the report. (L11–17)
- Balance and Payout reconciliation had a 12-hour download SLA. Daily activity ran from midnight through 11:59 pm, with reports normally available by noon the following day. Webhook notifications could arrive later. (L19–32)
- The 12-hour SLA excluded payout reconciliation for the first automatic payout after a manual payout plan and for automatic payouts more than 180 days after the previous automatic payout. (L34–37)
- Reports used the account’s settlement currency. Accounts with multiple settlement currencies could view each currency separately. (L39–43)
- Platforms could view their own activity, all connected accounts, a subset or one connected account. The **Connected accounts** filter defaulted to all connected accounts. A single account’s details page offered **View financial reports**. (L45–60)
- Platforms could not view reports for connected accounts that both had full Stripe Dashboard access and were outside platform control. Those accounts could generate their own reports. (L62)
- Dashboard users could schedule daily, weekly or monthly downloads, choose columns and currency for each report, and download it after an email notification. Setting the schedule to `None` stopped recurring runs. (L64–73)

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-reports-options-2026-11-07|reports/options · 2026-11-07]]
