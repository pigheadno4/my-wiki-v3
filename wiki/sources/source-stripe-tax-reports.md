---
title: "Stripe — Tax reporting"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/reports"
raw_files:
  - "stripe-tax-reports-2026-11-07.md"
tags: [stripe, tax]
---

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

- [[raw/stripe-tax-reports-2026-11-07|tax/reports · 2026-11-07]]
