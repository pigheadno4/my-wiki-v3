---
title: "Stripe — Choosing a tax report"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/reports/choosing-a-report"
raw_files:
  - "stripe-tax-reports-choosing-a-report-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide compared itemized, summarized and location reports for businesses preparing their own filings, working with tax advisers or reviewing tax data for accounting, audits and reconciliation. It said businesses using Stripe to file on their behalf did not need to use these reports directly.

## Key takeaways and detail locators

- **Itemized report.** The guide recommended this worldwide CSV for complex filings, audits and transaction searches. It described one row per line item per tax jurisdiction, including the addresses, product tax code, taxability reason, rate and calculated tax amount (L16–20, L27–37).
- **Summarized report.** For simpler filings and quick reviews, the guide described one aggregated row per jurisdiction showing total sales, taxable sales, tax collected and refunds for the selected period. It listed worldwide coverage (L16–19, L45–51).
- **Comparing totals.** Summarized and location reports excluded non-taxable transactions. The guide directed readers to select **Exclude non-taxable transactions** in the itemized report drawer before comparing itemized and summarized totals (L20, L37, L53).
- **Multichannel sales.** The guide directed sellers to itemized or summarized reports for imported third-party transactions. Sellers could also combine either export with other channels’ records outside Stripe without importing those records first. Both reports supported downloads, Reports API access and daily, weekly or monthly scheduling (L21–23, L39–41, L73).
- **Location reports.** The guide described a Dashboard-only view for each active US or Canadian registration, organized to match the state or provincial filing portal for the selected frequency and period. It offered no download, API access or scheduling. For a file, the guide suggested an itemized or summarized export for the same jurisdiction and period (L57–72).
- **Before filing.** Location reports used only Stripe transaction data and excluded imported and other off-Stripe transactions. They did not account for business-specific adjustments such as credits, prepayments or use tax owed on purchases. The guide recommended reviewing the report before filing (L73–74).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-reports-choosing-a-report-2026-11-07|tax/reports/choosing-a-report · 2026-11-07]]
