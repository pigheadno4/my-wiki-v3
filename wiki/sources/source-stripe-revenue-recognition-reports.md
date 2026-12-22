---
title: "Stripe — Revenue Recognition reports"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/reports"
raw_files:
  - "stripe-revenue-recognition-reports-2026-11-07.md"
tags: [stripe, revenue-recognition-reports]
---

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

- [[raw/stripe-revenue-recognition-reports-2026-11-07|revenue-recognition/reports · 2026-11-07]]
