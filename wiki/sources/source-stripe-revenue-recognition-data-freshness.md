---
title: "Stripe — Revenue Recognition data freshness"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/data-freshness"
raw_files:
  - "stripe-revenue-recognition-data-freshness-2026-11-07.md"
tags: [stripe, revenue-recognition-reports]
---

## Overview

The November 7, 2026 guide described estimated Revenue Recognition data availability across the Dashboard, Sigma, Reporting API and Data Pipeline, including accounting exceptions and ways to check freshness. Actual load times could vary.

## Key takeaways and detail locators

- After signup, account activation and access to Dashboard reports were expected within 10 hours. Accounts with large transaction volumes could take longer (L18–22).
- New transaction data was expected within approximately 3–4 hours of completion in the Dashboard, Sigma and Reporting API. Data Pipeline supported warehouse syncs every 6 hours, with new ledger entries expected within 8–9 hours. These estimates covered new Stripe activity, manual Revenue Recognition imports and uploaded transaction exclusions (L24–32).
- Legacy metered subscriptions’ unbilled usage estimates included usage submitted as of 24 hours earlier. Mobile app store data was expected 24 hours after connector import, and reports reflected estimated FX losses on Customer Balance transactions with a 24-hour delay (L38–42).
- Historical data was expected to reflect changes to revenue recognition rules or chart of accounts mappings within 24 hours. Reprocessed entries were expected to reflect corrections within 24 hours of reopening an accounting period (L43–44).
- Only for standalone invoices finalized after April 2025, accounting entries updated almost instantly, though changes could take up to four hours to appear in reports (L45–47).
- The guide directed readers to the Dashboard overview timestamp, the `data_load_time` column in Sigma’s `revenue_recognition_debits_and_credits` table and the `data_load_times` table shared in the warehouse. For the Reporting API, it linked to the separate Reports Data availability section (L49–56).

## Related

- [[stripe]]
- [[stripe-revenue-recognition-reports]]

## Raw Sources

- [[raw/stripe-revenue-recognition-data-freshness-2026-11-07|revenue-recognition/data-freshness · 2026-11-07]]
