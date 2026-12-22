---
title: "Stripe — Activity breakdown"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/activity-breakdown"
raw_files:
  - "stripe-reports-activity-breakdown-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## Overview

The November 7, 2026 guide described how platform account users could trace financial report totals to individual transactions in the Dashboard. It limited activity breakdown to platform account reports and documented filtering and CSV exports for reconciliation and analysis.

## Key takeaways and detail locators

- The access instructions directed users to click amounts in **Balance change from activity** on Balance summary, or in **Payout reconciliation** and **Ending balance reconciliation** on the Payout reconciliation report. The breakdown inherited the originating report’s date range and currency (L23–28).
- The closing integration notes also mentioned payout sections on Balance summary, a broader description than the access instructions gave. They did not specify which payout amounts to click there (L25, L140–145).
- Users could filter by customer, payment method type, country or product. Customer search accepted a name, email or ID (L34–41).
- **Download** exported all transactions matching the active filters across every page. **Edit columns** controlled the on-screen view. Export columns could be selected separately, as with itemized reports (L43–52).
- The guide said columns varied by report, although the captured tables listed identical columns and defaults for Balance change from activity (L58–82), Payout reconciliation (L84–108) and Ending balance (L110–134). All three described `amount`, `fee` and `net` in major currency units (L56–134).

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-reports-activity-breakdown-2026-11-07|reports/activity-breakdown · 2026-11-07]]
