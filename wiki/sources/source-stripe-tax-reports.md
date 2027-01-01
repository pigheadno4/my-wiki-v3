---
title: "Stripe — Tax reporting"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/reports"
raw_files:
  - "stripe-tax-reports-2026-12-29.md"
  - "stripe-tax-reports-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Tax reporting

The December 29, 2026 guide assigns reversals to the period when they occur in US and Canadian location reports, subject to exceptions for older reports. It also explains how to choose CSV exports, reconcile reported tax and review California software purchases.

Activate Stripe Tax before accessing reports. Completed transactions usually appear within 24 hours but can take up to 3 days. Use **Quick actions** > **Export transactions** for either CSV format. An OSS location’s itemized export covers all EU transactions, so select a country through **Quick actions** for a single-country export (L19–25, L275–290).

- US and Canadian location reports cover sales or use tax only. They include imports and tax customizations and place reversals in the period they occur. Periods starting before January 1, 2026 and some 2026 reports, depending on creation time, instead exclude both categories and place reversals in the original transaction’s period. Refunds cannot be reassigned. Disproportionate partial Tax API refunds can make reporting unreliable. Stripe recommends a full reversal and corrected transaction (L222–248).
- For California software sales, retain non-taxable transactions when investigating zero tax, allow additional `taxability_reason` values and avoid counting jurisdiction rows as purchases. The customer volume export tracks recorded purchases toward the 5 million USD buyer direct-payment threshold. The separate private-preview address-change CSV checks the same customer’s preceding 12 months of California transactions without determining liability or recalculating tax (L56–74, L263–271).

November 7, 2026 described a delay of up to 24 hours and placed location-report refunds in the original transaction’s period (L19, L208). December 29, 2026 gives a usual 24-hour delay with some transactions taking up to 3 days and documents occurrence-period reversals plus inclusion of imports and tax customizations, with the previous treatment retained for periods starting before January 1, 2026 and potentially some 2026 reports depending on creation time (L19, L228–238). Both captures prohibit refund reassignment. December also adds California software taxability reasons and separate customer review exports (November L84, L220–233, December L56–74, L110, L263–271).

Evidence — [[raw/stripe-tax-reports-2026-12-29|Tax reporting, December 29]] · L19–25, L44–78, L163–173, L222–248, L263–308, L347–373

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how to choose and reconcile Stripe Tax CSV exports and US and Canadian location reports, determine which filing period included a refund, and identify operations that changed the reported tax balance.

## Key takeaways and detail locators

- Completed transactions could take up to 24 hours to appear. In May 2024, Stripe split some jurisdictions and renamed others across all three reports, so jurisdiction names could differ across that date (L13–28).
- **Itemized exports** could contain several rows per line item when multiple jurisdictions imposed tax. They included non-taxable transactions unless excluded. The guide recommended them for US sub-state reporting and advised filtering domestic transactions out of an EU One Stop Shop export. Both CSV formats preselected a sole registered jurisdiction, and clearing that filter broadened the geographic scope (L38–52, L145).
- **Summarized exports** grouped transactions by jurisdiction, sometimes with separate rows for different currencies or rates. They excluded non-taxable transactions and accounted for negative subscription prorations and unused-time credits across all columns. The guide suggested them for country-level filings, VAT OSS and simpler US states (L137–147).
- **Reconciliation** depended on currency and transaction type. Stripe recorded calculations in the integration currency, which could differ from presentment, settlement and filing currencies. It used available transaction-time exchange rates for filing conversion. The itemized schema distinguished liability dates, tax-rule dates and creation times, and linked reversals to original transactions. The summarized schema separated sales from reversals and defined `filing_tax_payable` as tax collected less tax refunded in filing currency (L32–36, L56–135, L151–182).
- **Location reports** covered sales or use tax for US and Canadian registrations. They were viewable only in the Dashboard, followed local filing periods and formats, and could differ from final filings because they omitted adjustments beyond transaction data, such as prepayments. Coverage began January 1, 2023, with fiscal annual periods from 2024 onward. The guide directed readers to CSV exports for 2022 and itemized exports for other tax types (L17, L196–204, L214–218). State-specific links appear at L220–231.
- Location reports assigned refunds to the original transaction’s period regardless of refund date and disallowed reassignment. A partial Tax API refund that left tax disproportionate to the subtotal could make reporting unreliable. Taxable and non-taxable amounts would not adjust automatically, and the reversal reason would be absent. Stripe recommended fully reversing the transaction and creating a corrected one (L206–212).
- **Access** began on the Dashboard’s Locations page. Export controls included date range, time zone and jurisdiction. Daily, weekly or monthly emails notified users when exports were ready for Dashboard download. Location reports could neither be scheduled nor downloaded. The Reports API offered programmatic retrieval of both CSV formats. Stripe recommended least privilege and the View Only role for trusted third parties accessing reports (L200, L233–298).
- **Reported tax increases** included completed Checkout payments, including through Payment Links, and finalization of one-off or subscription invoices from `draft` to `open` before payment. Moving an `uncollectible` invoice to `paid` through the Pay Invoices API, voiding a credit note and creating a Tax API transaction also increased the balance. The guide covered Tax API transactions and operations on Stripe objects with `automatic_tax[enabled]=true`. It treated transactions as effective at finalization without later recalculation (L300–312).
- **Reported tax decreases** included voiding an invoice, marking it uncollectible, creating a credit note, refunding an invoice or Checkout Session charge, and creating a Tax API reversal. A linked credit note and refund counted once. The decrease persisted if the linked refund failed or was canceled. Without a credit note, Stripe reversed the decrease on refund failure or cancellation (L314–320).
- Failed or canceled payments on finalized invoices, disputes upheld by the cardholder’s bank and refunds of uncaptured amounts did not reduce reported tax. This included the uncaptured difference after a partial manual Checkout capture (L322–326).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-reports-2026-12-29|December 29, 2026 · Tax reporting]]

- [[raw/stripe-tax-reports-2026-11-07|tax/reports · 2026-11-07]]
