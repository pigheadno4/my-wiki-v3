---
title: "Stripe — Fees report schema and parameters"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/report-types/fees"
raw_files:
  - "stripe-reports-report-types-fees-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## Overview

The November 7, 2026 guide documented summary and transaction-level reports for fees charged by Stripe, networks and external partners against Stripe balances, Fee credits balances and financial accounts. It described fee data as accessible 96 hours after a fee affected the balance and offered CSV downloads through the Dashboard (L9).

## Key takeaways and detail locators

- **Balance transaction date.** `all_fees.balance_transaction_created.itemized.2` and `all_fees.balance_transaction_created.summary.2` used the date the fee transaction affected the Stripe balance (L15–16, L22–44).
- **Incurred date.** `all_fees.incurred_at.itemized.2` and `all_fees.incurred_at.summary.2` used the date of the originating event that incurred the fee (L17–18, L64–79, L93).
- **VAT invoice month.** `all_fees.vat_invoice_v2.itemized.2` and `all_fees.vat_invoice_v2.summarized.2` required `tax_invoice_month`. The four date-based reports required `interval_start` and `interval_end`. All six listed `currency` and `columns` as optional. Only the two date-based itemized reports also listed `fee_category` and `timezone` as optional inputs (L13–20).
- **Summary totals.** All three summary schemas grouped fees by product feature and described `tax` as included in `amount`. Both fields used major currency units (L28–33, L70–75, L112–118).
- **Itemized attribution and settlement.** The CSV schemas distinguished balance and fee transaction IDs, identified the originating object when present through `incurred_by` and `incurred_by_type`, and recorded settlement time and method. For invoices, `settled_at` meant the date Stripe sent the invoice (L47–57, L89–99, L132–142).
- **Deprecated CSV columns.** All three itemized schemas directed readers to replace `balance_transaction_description` with `fee_description` and `fee_category` with `product` and `suite`. Stripe no longer maintained the `fee_category` output column and warned that its data might be incomplete. Its separate listing as an optional run parameter applied to the two date-based itemized reports (L15–18, L45–46, L55, L87–88, L97, L130–131, L140).

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-reports-report-types-fees-2026-11-07|reports/report-types/fees · 2026-11-07]]
