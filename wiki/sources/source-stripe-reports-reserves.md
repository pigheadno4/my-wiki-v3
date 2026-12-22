---
title: "Stripe — Reserve releases report"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/reserves"
raw_files:
  - "stripe-reports-reserves-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## Overview

The November 7, 2026 guide described a Dashboard report visible only to accounts holding funds in reserve. It showed scheduled releases to the available balance by date and currency. The release date marked the expected start of processing and did not guarantee when funds would become available.

## Key takeaways and detail locators

- The report defaulted to the next 30 days. Users could extend the end date but could not select a past start date. The currency filter listed only currencies with scheduled releases in the selected range. (L13–15)
- Each row totaled scheduled releases for one date and currency, excluding amounts already released. Reserved funds counted toward the total on the Balances page, which did not show release dates. (L17)
- Scheduled amounts could decrease if Stripe used reserved funds to cover refunds, disputes or a negative balance before release. (L19–21)
- Releases were scheduled for midnight UTC, so the account time zone could show a different date. CSV exports retained the displayed rows and filters but always used UTC for dates and times. (L14, L23–25)
- Daily data processing began at 00:00 UTC and could take up to 12 hours. New reserves and recent releases could take up to a day to appear. The report showed the last update and the next expected update. (L27–31)
- The default columns were `currency` for the three-letter code, `release_date` for the expected UTC processing start date and `scheduled_release_amount` for the expected total in major currency units. (L37–43)

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-reports-reserves-2026-11-07|reports/reserves · 2026-11-07]]
