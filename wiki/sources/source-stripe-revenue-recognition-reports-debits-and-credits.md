---
title: "Stripe — Revenue Recognition debits and credits report"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/reports/debits-and-credits"
raw_files:
  - "stripe-revenue-recognition-reports-debits-and-credits-2026-11-07.md"
tags: [stripe, revenue-recognition-reports]
---

## Overview

The November 7, 2026 Revenue Recognition guide described how to reconcile and audit general ledger entries, trace corrections to closed accounting periods, and prepare a CSV for import into QuickBooks Online.

## Key takeaways and detail locators

- The report listed transaction currency and amount, debit and credit account names, and their general ledger codes. **Accounting period** was null for open periods, while **Open accounting period** was null for closed periods. (L18–29)
- The Dashboard’s **Entries** filter defaulted to **All**. **Corrections** showed only adjustments to closed periods. These appeared in the current period, with **Original accounting period** identifying the period of the transaction being corrected. (L37–44, L56–62)
- The guide identified past transaction imports, changes to chart of accounts mappings or revenue rules, and revenue settings updates as correction triggers. Stripe system updates could also trigger corrections. To apply corrections directly to the original periods, the guide instructed users to reopen those periods through accounting period control. (L46–54)
- For QuickBooks Online, the guide directed users to select a date range, choose **Download in QuickBooks format**, verify that Revenue Recognition mappings matched the QuickBooks Chart of Accounts, and download the CSV. The documented workflow ended at download. (L64–73)
- The CSV included **Journal No.** in `SJE-YYYYMMDD-CURRENCY-01` format, **Journal Date** in `MM/DD/YYYY` format, the mapped **Account Name**, and a **Journal/Description** summary. **Debits** and **Credits** held net account amounts, with the opposite field blank for each entry. (L75–84)

## Related

- [[stripe]]
- [[stripe-revenue-recognition-reports]]

## Raw Sources

- [[raw/stripe-revenue-recognition-reports-debits-and-credits-2026-11-07|revenue-recognition/reports/debits-and-credits · 2026-11-07]]
