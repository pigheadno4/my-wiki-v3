---
title: "Stripe — Choosing a tax report"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/reports/choosing-a-report"
raw_files:
  - "stripe-tax-reports-choosing-a-report-2026-12-29.md"
  - "stripe-tax-reports-choosing-a-report-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Choose which Stripe Tax report to use

Choose the worldwide itemized report for transaction-level audits and complex filings, the worldwide summarized report for jurisdiction totals, or a Dashboard-only location report for US or Canadian state or provincial filing preparation. Businesses using Stripe to file on their behalf need not use these reports directly.

- Itemized and summarized exports support downloads, the Reports API and daily, weekly or monthly scheduling. Exclude non-taxable transactions from the itemized export before comparing totals with the summarized report. Both exports can be combined with other sales records without importing them first.
- Each active US or Canadian registration has a location report for the selected filing frequency and period. It cannot be downloaded, scheduled or accessed through the API. Review gross-adjusted amounts using an itemized export of imported data and check business-specific adjustments before filing.

> [!warning] Contradiction
> The December 29 guide explicitly includes imported transactions in location reports (L76), yet also says these reports rely entirely on Stripe transaction data and omit transactions outside Stripe (L77). The guide does not reconcile those statements. Check imported records and other sales separately before filing.

On November 7, 2026, the guide excluded imported transactions from location reports and directed readers to itemized or summarized reports for those records (L73–74). On December 29, 2026, it explicitly included imports, warned that imported tax amounts may conflict with Stripe’s taxability determination and described warnings for gross-adjusted amounts, while retaining the broader outside-Stripe exclusion (L76–77). December also added Dashboard paths (L20) and documented reversal-period treatment and tax customizations, subject to previous behavior for some reports, including all periods before January 1, 2026 (L60). US and Canadian location reports remained Dashboard-only, without downloads, API access or scheduling (November L69–72, December L72–75).

Evidence — [[raw/stripe-tax-reports-choosing-a-report-2026-12-29|Choose which Stripe Tax report to use, December 29]] · Comparison table L16–24, Itemized report L28–42, Summarized report L46–54, Location report L58–77, Create a custom report L79–81.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-tax-reports-choosing-a-report-2026-12-29|December 29, 2026 · Choose which Stripe Tax report to use]]

- [[raw/stripe-tax-reports-choosing-a-report-2026-11-07|tax/reports/choosing-a-report · 2026-11-07]]
