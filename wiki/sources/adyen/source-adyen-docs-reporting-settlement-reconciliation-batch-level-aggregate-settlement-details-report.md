---
title: "Aggregate settlement details report | Adyen Docs"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/reporting/settlement-reconciliation/batch-level/aggregate-settlement-details-report"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/reporting/settlement-reconciliation/batch-level/aggregate-settlement-details-report/2026-12-27.md"
  - "adyen/docs/reporting/settlement-reconciliation/batch-level/aggregate-settlement-details-report/2026-09-15.md"
tags: [adyen, reporting, settlement-reconciliation, aggregate-report, merchant-payout]
---

## Overview

The Adyen Aggregate settlement details report supports batch-level settlement reconciliation for company and merchant accounts. It groups credits, debits and transaction counts by merchant account, store, terminal, payment method, journal type and creation date. Users can retrieve it manually or automatically. The Customer Area reporting period follows Batch Closed Date and uses the account time zone (2026-12-27, lines 17–36, 76–79).

## Key takeaways

The first two lines summarize the report. Each line below the header is a separate entry. Account settings can produce additional columns beyond the sample (2026-12-27, lines 42–64).

Store and Terminal ID are empty for balance-level bookings or when the respective dimension is disabled. Creation Date represents the sale day for payment-level bookings and the Adyen booking timestamp for balance-level bookings (lines 73–79).

Gross amounts use transaction currency and net amounts use settlement currency. Net debit and credit deduct Bank/Card Commission. Negative DCC Markup indicates an account credit (lines 91–100).

Optional columns include Payable booking date, Settlement Flow and a MerchantPayout-only payout reference for bank-statement matching. The reference alone cannot confirm receipt (lines 102–110).

Column configuration requires one of four specified roles. Changing column selection or order in the Customer Area can affect automated systems (lines 112–132).

> [!warning] Contradiction
> Conflict identified by the wiki in the documented Customer Area navigation. The 2026-09-15 guide instructs users to open Settings > Report columns and select Configure for the report (lines 122–130). The 2026-12-27 guide directs users to Reports > Reports overview, then to select the report and open Column configuration (lines 123–132). Both retain the same four configuration roles, automation warning and steps for choosing, ordering and saving columns (2026-09-15, lines 113–130, and 2026-12-27, lines 114–132). Neither capture establishes that the earlier route stopped working. December adds BankInstructionReturned to the examples of common journal types without establishing when it became available (2026-09-15, lines 80–89, and 2026-12-27, lines 80–90).
>
> The wiki summary for 2026-09-15 overstated which lines count as entries and implied that multiple country codes always appear. Both captures distinguish the first two summary lines from the entries below the header. The header itself is excluded from the entry count. The summary lists country codes only when there is more than one and aggregation criteria only when special criteria apply (2026-09-15, lines 48–60, and 2026-12-27, lines 48–60).

## Related

- [[adyen]] · [[adyen-reporting]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 [[adyen]] Docs snapshot defines the Aggregate settlement details report for **batch-level** settlement reconciliation. It shows payout batches in a selected date range, with credits, debits and transaction counts split by merchant account, store, terminal, payment method, journal type and creation date. This is an aggregate entry report, distinct from a transaction-level Settlement details report. [[adyen-reporting]]

### Key takeaways · 2026-09-15

- The report is available at company-account and merchant-account scope. It can be retrieved manually or automatically. The selected Customer Area date range follows **Batch Closed Date**, which is the date the settlement batch closed and resulted in `MerchantPayout` and/or `BalanceTransfer` to the next batch. The report uses the account's time-zone setting. See raw lines 19–36, 75–79.
- Its first two lines summarize account code, start/end dates, possible aggregation criteria and multiple country codes. Subsequent lines are separate aggregate entries. Default fields include account/store/terminal, batch number, method, creation date/time zone, journal type, gross and net debit/credit columns, exchange rate, commission, DCC markup and transaction count. Store and terminal are empty for balance-level bookings such as `MerchantPayout` or fees, or when that dimension is not enabled. See raw lines 44–99.
- **Creation Date** is the sale day for payment-level bookings, related to terminal transaction or capture date; for balance-level bookings it is the Adyen booking timestamp. **Gross Currency** is transaction currency; **Net Currency** is settlement currency. Gross and net debit/credit occupy distinct columns; the raw defines `Net Debit` and `Net Credit` as request amounts less Bank/Card Commission. Bank/Card Commission includes markup, scheme fee and interchange. A negative DCC Markup indicates a credit to the account, not a universal sign rule for all amount fields. See raw lines 73–99.
- Optional fields include Payable booking date, a `MerchantPayout`-only payout reference, and Settlement Flow. The payout reference can match the description of a transfer on a bank statement, but its presence in this report does not prove that a particular bank received funds. Account-dependent reports may contain columns beyond the sample. Configuring columns or their order can affect automated consumers and requires one of Merchant admin, Merchant report, Merchant financial or Merchant POS Report roles. These are **column-configuration** roles; this page does not state a separate role requirement for generating the report. See raw lines 38–42, 101–130.

### Detail locators · 2026-09-15

- **Purpose, aggregation dimensions, account scope, date range and time zone:** raw lines 15–36.
- **Summary and entry structure:** raw lines 44–64.
- **Default journal, currency, amount, fee and count fields:** raw lines 66–99.
- **Optional columns, payout-reference scope and configuration roles:** raw lines 101–130.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-reporting]]
- [[source-adyen-docs-reporting-settlement-reconciliation-transaction-level-settlement-details-report]] — distinct transaction-level report

## Raw Sources

- [[raw/adyen/docs/reporting/settlement-reconciliation/batch-level/aggregate-settlement-details-report/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/reporting/settlement-reconciliation/batch-level/aggregate-settlement-details-report/2026-09-15|Aggregate settlement details report — collected 2026-09-15]]
