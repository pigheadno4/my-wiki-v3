---
title: "Stripe — Revenue Recognition reports"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/reports"
raw_files:
  - "stripe-revenue-recognition-reports-2026-12-29.md"
  - "stripe-revenue-recognition-reports-2026-11-07.md"
tags: [stripe, revenue-recognition-reports]
---

## December 29, 2026 · Revenue Recognition reports

For an all-currency Revenue Recognition export, remove the prefilled **Currency** filter in **Download to system**. Stripe’s Dashboard guide covers revenue analysis, transaction audits and CSV exports for financial reporting.

- The currency default applies to trial balance, period summary, income statement, balance sheet, accounts receivable aging, debits and credits, and revenue waterfall reports. You can change the currency before downloading. (L113–118)
- Available filters vary by report. Every exported row must match all selected filters. Summary, custom and metadata CSV formats include the selected filter fields. (L119–129)
- The guide advises allowing four hours for Stripe-processed transaction data to appear in the Dashboard. Open-period figures can change until closing. (L11, L49)

On November 7, 2026, the guide said exports included all currencies by default (L111). On December 29, 2026, it described **Download to system** as preselecting the viewed report’s currency for seven reports. Remove that filter for all currencies and check any additional filters before reconciling totals (L113–129). The captures establish a change in documented guidance without dating a rollout.

Evidence — [[raw/stripe-revenue-recognition-reports-2026-12-29|Revenue Recognition reports, December 29]] · Filter exported data, L111–129, especially L113–120 for currency selection and combined filters and L122–129 for report-specific examples and CSV fields.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described automatically generated Revenue Recognition reports for analyzing recognized, deferred and booked revenue in the Stripe Dashboard. It covered account configuration, recognition timing, transaction audits and CSV exports.

## Key takeaways and detail locators

- Stripe generated reports from transactions it processed and advised allowing four hours for data to appear in the Dashboard. Separately, the guide stated that all report information was accessible after data import. (L11, L27–29)
- The integration required modeling subscriptions with products, prices and customers, setting taxes through `default_tax_rates` instead of line items, and applying discounts through the `discount` object instead of invoice items. Applicable recognition requirements varied with business location and the goods or services sold. (L13–21)
- Default charts showed net recognized revenue, monthly ending deferred revenue balances and revenue booked at invoice finalization, which might still be unrecognized. Open-period figures could change until closing. The guide described full recognition of usage-based revenue when invoices finalized or when the accounting period closed, without specifying precedence. (L35–37, L47–51)
- The recognized revenue breakdown reflected refunds, disputes and contra revenue. The waterfall showed expected recognition from historical billings. It excluded potential future billings and their revenue, and its estimates changed as billings were added. (L63–71)
- The Statements tab included the trial balance, period summary, income statement, balance sheet, accounts receivable aging, and debits and credits reports. Selecting **Net change** in the trial balance opened transaction-level activity for the account. The **Entries** filter in debits and credits could isolate corrections. (L84–89, L119)
- CSV exports included all currencies by default. The guide listed summary, product, price, customer, invoice, line item and metadata groupings. It identified event type, invoice event type, line item event type and QuickBooks formats specifically for debits and credits. The QuickBooks Online export grouped entries by accounting period and currency and netted debits and credits by account. (L95–111)

## Related

- [[stripe]]
- [[stripe-revenue-recognition-reports]]

## Raw Sources

- [[raw/stripe-revenue-recognition-reports-2026-12-29|December 29, 2026 · Revenue Recognition reports]]

- [[raw/stripe-revenue-recognition-reports-2026-11-07|revenue-recognition/reports · 2026-11-07]]
