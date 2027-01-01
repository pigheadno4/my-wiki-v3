---
title: "Adyen batch-level settlement reconciliation"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/reporting/settlement-reconciliation/batch-level"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/reporting/settlement-reconciliation/batch-level/2026-12-27.md"
  - "adyen/docs/reporting/settlement-reconciliation/batch-level/2026-09-15.md"
tags: [adyen, reporting, settlement, reconciliation]
---

## Overview

Merchants use the Aggregate Settlement Details Report to find settled payout batches and other account movements for a date range and reconcile batches against their bank statement. The report shows Adyen’s settlement and fee data. It does not independently confirm bank receipt or describe how an external acquirer processed transactions (2026-12-27, lines 17–21 and 86–88).

## Key takeaways

Find entries by Batch Number. A batch can span creation dates, payment methods, journal types and currencies. Batch 604 illustrates separate Settled and Balancetransfer entries in several currencies (2026-12-27, lines 23–58).

For Settled entries, Net Credit is Gross Credit less Bank/Card Commission and DCC Markup. Num Txs gives the transaction count. Batch 608 illustrates summing net credits and commissions in EUR and counting transactions across three entries. One entry contains just one transaction (2026-12-27, lines 60–82).

If amounts differ from an acquirer’s reports, check who processed the transactions. Under the merchant’s own agreement with an external acquirer, that acquirer pays the merchant directly. These transactions fall outside Adyen batches. Reconcile them separately using the External settlement detail report and the acquirer’s reports. For Adyen-acquired transactions, check possible discrepancies such as weekend sales or unsettled payments. In either case, contact Adyen Support if the difference remains unexplained (2026-12-27, lines 86–94).

> [!info] Documentation changes
> The 2026-09-15 guide ended its instructions with the batch 608 example and linked to the settlement reconciliation landing page under the transaction-level label (lines 70–86). The 2026-12-27 guide adds troubleshooting for discrepancies with acquirer reports. It distinguishes transactions paid directly under the merchant’s own external-acquirer agreement from those acquired by Adyen and directs merchants to Support for any unexplained difference after the applicable checks (lines 84–94). The transaction-level link now points directly to that guide (lines 96–98). Batch identification, journal and currency distinctions, and Settled-entry calculations remain unchanged (2026-09-15, lines 17–82 and 2026-12-27, lines 17–82). The earlier wiki summary of the 2026-09-15 capture was too categorical in warning against treating an aggregated entry as one payment. Both captures describe grouped entries, but the Amex row has Num Txs of 1. Read the count for each entry (2026-09-15, lines 62–67 and 78–80 and 2026-12-27, lines 62–67 and 78–80).

## Related

- [[adyen]] · [[adyen-reporting]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen webpage snapshot explains how to use the **Aggregate Settlement Details Report** to identify payout batches in a date range and compare their reported totals with a bank statement. It is a batch-level report workflow, not a transaction-by-transaction ledger or independent evidence that a bank received a payout. See [[adyen]] and [[adyen-reporting]].

### Key takeaways · 2026-09-15

- Find a batch by **Batch Number**. One batch may occupy multiple report entries because its settlements span creation dates, payment methods, journal types, or currencies (raw lines 23–34). A batch number alone therefore does not identify a single row or a single currency amount.
- For entries whose **Journal Type** is `Settled`, the guide describes each entry as a group of transactions. `Gross Credit` is the group total, `Bank/Card Commission` and `DCC Markup` are deductions, `Num Txs` is its transaction count, and `Net Credit` is described as gross less those two fee/markup amounts (raw lines 60–68). Do not apply that formula to every journal type or treat an aggregated entry as one payment.
- The examples illustrate two distinct tasks: batch 604 has `Settled` and `Balancetransfer` rows across USD, EUR, and SEK (raw lines 36–58); batch 608 totals `Net Credit`, commission, and transaction counts in EUR from three `Settled` rows (lines 70–82). These are examples, not universal values or a rule to add unlike currencies. The table has separate `Net Debit (NC)` and `Net Credit (NC)` columns; no universal sign convention is established on this page.
- The guide frames reconciliation **against a bank statement**. The report supplies a batch identifier and report amounts to compare; this page contains no bank-statement entry or receipt confirmation for any particular batch. Its description of `Net Credit` as an amount settled to a bank account must be read within that comparison workflow.

### Detail locators · 2026-09-15

- `Step 1: Find settlement batches`, raw lines 23–58: batch number, reasons for multiple entries, and the mixed-journal/mixed-currency illustration.
- `Step 2: Find the total transaction amounts and fees in a batch`, raw lines 60–82: `Settled`-entry fields and same-currency EUR calculation example.
- `See also`, raw lines 84–86: navigation to transaction-level reconciliation for a different grain.

### Related · 2026-09-15

- [[adyen-reporting]] — reporting and reconciliation evidence boundary.
- [[source-adyen-docs-reporting-settlement-reconciliation-batch-level-aggregate-settlement-details-report]] — report-specific fields and generation details.
- [[source-adyen-docs-reporting-settlement-reconciliation-transaction-level]] — transaction-level reconciliation route.

## Raw Sources

- [[raw/adyen/docs/reporting/settlement-reconciliation/batch-level/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/reporting/settlement-reconciliation/batch-level/2026-09-15|Batch-level reconciliation, fetched 2026-09-15]]
