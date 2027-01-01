---
title: "Stripe — Revenue Recognition data import"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/data-import"
raw_files:
  - "stripe-revenue-recognition-data-import-2026-12-29.md"
  - "stripe-revenue-recognition-data-import-2026-11-07.md"
tags: [stripe, revenue-recognition-data-import]
---

## December 29, 2026 · Revenue Recognition data import

Stripe Revenue Recognition CSV imports bring external sales into reports, adjust recognition schedules, exclude transactions from revenue or add manual journal entries. They leave underlying payments and invoices unchanged, move no money, create no Billing subscriptions and do not import external sales into Stripe Tax.

- Manual uploads, including exclusions, take approximately 3–4 hours to appear in reports. Check the import result, then confirm the record is `Active` and included in reports. `Processing` means Stripe recorded the data but reports do not yet reflect it. Mobile app store connector data is processed approximately 24 hours after connector import. (L11–13)
- General imports require a transaction ID on every row. External sales also require a booked date, recognition start and end dates, amount and account-supported currency. Split amounts must total the original amount. Use the invoice itself for overrides or exclusions of invoice-linked payments. Stripe ignores previously imported exclusion IDs without changing existing exclusions. (L76–89, L95, L109)
- Manual journal entries require an open accounting period and a transaction in the same Stripe account and live or test mode. Applying transactions to closed periods generates corrections. To apply past transactions directly, open the relevant period and wait for recalculation without re-importing. Follow India’s data locality requirements for India-related imports. (L26, L125, L135–143)

November 7, 2026 described three import workflows and estimated 3–4 hours for report updates after upload, without distinguishing connector timing or explaining duplicate exclusions (L9–24, L91–101). December 29, 2026 explicitly limits imports to reporting, retains the estimate for manual uploads, adds status and report checks, and gives mobile app store connectors a separate processing estimate of approximately 24 hours (L9–13). It also clarifies that an upload consisting entirely of previously imported exclusions succeeds without changing anything (L95).

Evidence — [[raw/stripe-revenue-recognition-data-import-2026-12-29|Revenue Recognition data import, December 29]] · L9–13 for scope, timing and report verification. Exclusion import L95–112 for duplicate handling, accounting effects and invoice IDs. Journal entry import L118–139 and Open accounting periods L141–143 for validation and corrections.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described three CSV import workflows for Revenue Recognition. General imports brought in external transactions or adjusted Stripe recognition schedules, exclusion imports removed transactions from revenue, and journal entry imports added manual accounting entries. The guide estimated that reports took approximately 3–4 hours to update after an upload, including exclusions.

## Key takeaways and detail locators

- **General imports** required a transaction ID on every row. External transactions also required a booked date, recognition start and end dates, amount and currency. Dates used UTC `YYYY-MM-DD`, amounts omitted currency symbols, and the three-letter ISO 4217 currency had to be supported by the Stripe account. (L30–45, L60–78, L84–88)
- **Schedule changes** used the invoice line item ID in the split transaction ID field for a service-period override, or distinct identifiers for parts of a split transaction. Split amounts had to total the original amount. Stripe ignored overrides on invoice-linked payments, so the guide directed users to override the invoice itself. (L47–58, L86–89)
- **Exclusion imports** accepted IDs for invoices, invoice items, invoice line items and standalone payments. Invoice-linked charges or payments required the invoice ID for exclusion. (L22, L91–93, L103–110)
- **Exclusion accounting** depended on payment status. For cash payments, Stripe offset recognized revenue through the Exclusion account without reversing cash received. For customer credit balance payments, Stripe debited Customer balance and credited Customer balance adjustments. Unpaid exclusions generated no journal entries and were treated as if the transaction had never occurred. Excluding a paid transaction affecting a closed period could generate corrections. (L95–101)
- **Manual journal entries** required an open accounting period date in UTC `YYYY-MM-DD`, default Stripe debit and credit account names, a numeric settlement amount without currency symbols, a three-letter ISO 4217 settlement currency and a transaction ID present in the same account and live or test mode. Only standalone charges could use a charge ID. Invoice-linked charges required the invoice ID. Optional GL names and codes had to match custom account mappings. Missing presentment amounts and currencies defaulted to settlement values. (L116–137)
- **Past periods** were subject to separate general guidance. Applying a transaction to a closed period generated corrections. Direct application to a past period required opening it. If the period had been left closed, users could reopen it and wait for report recalculation without re-importing. The manual journal entry validation still required an open period. (L134, L139–141)
- **Data locality and review** mattered for imports. The guide called for compliance with India’s data locality requirements for India-related data. Activity logs recorded completed imports of all three types and deletions of imported data, including who made the change and when. (L26, L143–147)

## Related

- [[stripe]]
- [[stripe-revenue-recognition-data-import]]

## Raw Sources

- [[raw/stripe-revenue-recognition-data-import-2026-12-29|December 29, 2026 · Revenue Recognition data import]]

- [[raw/stripe-revenue-recognition-data-import-2026-11-07|revenue-recognition/data-import · 2026-11-07]]
