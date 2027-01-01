---
title: "Adyen Balance Platform Payout Report"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/reports-and-fees/payout-report"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/reports-and-fees/payout-report/2026-12-27.md"
  - "adyen/docs/platforms/reports-and-fees/payout-report/2026-09-15.md"
tags: [adyen, platforms, reporting, payouts, reconciliation]
---

## Overview

The Adyen for Platforms Balance Platform Payout Report covers platforms with daily, weekly or monthly scheduled payouts to users. Platforms can schedule hourly reports, daily reports or both in the Customer Area, or generate a report manually for a specific day. Adyen includes payouts processed during the period, the account holders and contributing debits and credits. A period without payouts produces an empty report (2026-12-27, lines 19–29).

## Key takeaways

Adyen makes hourly data available one to three hours after the reporting time. Hourly filenames use UTC intervals and the guide specifies CET for transaction timestamps. Daily instructions give a midnight-to-midnight CEST window and approximate availability at 2 AM CEST, but the daily examples use CET (2026-12-27, lines 39–61).

Filter by Account Holder, Balance Account and Currency. The wiki flags a discrepancy between the one-record description and the sample’s multiple rows per account and currency (lines 31, 70–91).

Adyen considers existing and expected balances. Pending amounts withheld from payouts leave a rolling balance carried forward. In the Balance Platform Accounting Report, find transfers booked before the payout date with value dates after it (lines 33–37). A full payout is expected to leave zero on the booked bankTransfer row. Neither booking nor the payout initiation date proves beneficiary-bank receipt (lines 110–115, 127–128, 140).

> [!warning] Contradiction
> Conflict in the documented reporting frequencies. The 2026-09-15 guide called the report daily but listed daily, weekly or monthly frequency (lines 19–29, 39–41). The 2026-12-27 guide distinguishes daily, weekly or monthly payout sweeps from hourly or daily report generation, or both. Manual generation remains available for a day. The empty-report rule now applies to each generation period (lines 19–29). December adds hourly availability and UTC filename intervals (lines 39–49). Daily timing and filenames remain unchanged, although December’s daily examples use CET alongside CEST instructions (September lines 21–23, 39 and December lines 53–59). The wiki also corrects its 2026-10-18 summary at line 22, which overstated how settings affect default columns. Both captures say standard columns are included by default in every report and platforms can add optional columns in the Customer Area (2026-09-15, lines 45, 72, 119–133 and 2026-12-27, lines 65, 95, 142–156). Payment Method remains optional in both (September line 131 and December line 154). Both samples still show several rows for one account and currency despite the single-record wording (September lines 31, 49–68 and December lines 31, 72–91).

## Related

- [[adyen]] · [[adyen-reporting]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

The Balance Platform Payout Report is an Adyen for Platforms report for platforms with scheduled daily, weekly or monthly payout sweeps. The page calls it a daily report, says data becomes available shortly after daily payout processing at approximately 2:00 AM CEST, and describes payouts processed from midnight to midnight CEST with their contributing debit and credit transactions. No payout day yields an empty report. A report line or payout initiation date does not independently prove beneficiary-bank receipt. [[adyen]] [[adyen-platforms]] [[adyen-reporting]]

### Key takeaways · 2026-09-15

- **Account and transaction scope:** filter by Account Holder, Balance Account and Currency to inspect a payout for a particular account. The prose says one record line per account and currency, yet the displayed sample has multiple captured-payment rows plus a negative booked `bankTransfer` row for each account/currency. Preserve the transaction-row view and treat the prose as a grain ambiguity rather than assuming a single aggregate line.
- **Balances and timing:** available payout amount considers present balance and expected future debits/credits. Pending refunds or chargebacks can be withheld, leaving a non-zero rolling balance carried into the next report. To investigate it, the page directs readers to the Balance Platform Accounting Report, filtering transfers with booking date before and value date after the payout date. The sample's positive capture rows and negative booked bank-transfer row bring rolling balance to zero; these signs are examples, while `Balance (PC)` is defined as the amount debited or credited in payment currency.
- **Identifiers and columns:** standard columns include Account Holder, Balance Account, Currency, Transfer Id for a pending debit/credit, Transaction Id for a completed debit/credit, Booking Date, Value Date, Category, Type, Status, Balance (PC), Rolling Balance (PC), Reference, Description, Counterparty Balance Account Id, PSP payment references and Payout Date. Optional columns include PSP modification references, Store, Payment Method, Managed Risk Blocked Amount and Platform Payment Split Type. Do not collapse pending transfer and completed transaction IDs or infer a matching bank credit from them.
- **Date qualification:** the page describes the report's processing window and approximate availability in CEST, while the Payout Date column is defined as the date in CET when payout is initiated. Booking Date is the booking time and Value Date is when funds are available, with separate timezone columns. These are different clocks and meanings; the guide does not resolve daylight-saving interpretation across them.
- **Retrieval and evidence:** Customer Area can generate reports automatically on a schedule or manually for a day; the page lists frequency as daily, weekly or monthly despite calling the report daily. Default and added columns can vary by report settings, and a generated report may contain columns absent from the sample. The CSV pattern is `balanceplatform_payout_report_YYYY_MM_DD.csv`. Report rows and a booked bank transfer support platform-ledger reconciliation, not a beneficiary statement, legal ownership conclusion or payout-success guarantee.

### Detail locators · 2026-09-15

- Raw lines 15–41: scheduled-sweep eligibility, CEST window and approximate availability, empty reports, Customer Area generation, account/currency filter and rolling-balance investigation.
- Raw lines 43–68: sample row set with multiple capture rows and negative booked bankTransfer entries; compare against one-line prose at line 31.
- Raw lines 70–117: standard columns and definitions for transfer/transaction IDs, dates/time zones, category/type/status, signed Balance (PC), Rolling Balance and Payout Date.
- Raw lines 119–133: optional modification, Store, Payment Method, Managed Risk Blocked Amount and split-type columns.

### Related · 2026-09-15

- [[source-adyen-docs-platforms-reports-and-fees-balance-platform-accounting-report]] — transfer booking/value-date detail for withheld balances.
- [[source-adyen-docs-platforms-payout-webhooks]] — separate transfer status events.
- [[source-adyen-docs-platforms-managed-payouts]] — scheduled-payout context.

## Raw Sources

- [[raw/adyen/docs/platforms/reports-and-fees/payout-report/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/reports-and-fees/payout-report/2026-09-15|Balance Platform Payout Report snapshot, fetched 2026-09-15]]
