---
title: "Stripe — Tax report parameters and CSV schemas"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/report-types/tax"
raw_files:
  - "stripe-reports-report-types-tax-2026-12-29.md"
  - "stripe-reports-report-types-tax-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## December 29, 2026 · Tax report

Stripe documents four additional possible values for the optional `taxability_reason` CSV column in `tax.itemized_export.1`. The Tax report reference covers itemized transactions, jurisdiction summaries and Connect platform itemized transactions.

- All three reports require `interval_start` and `interval_end`. Each accepts `timezone`, `decimal_separator` and `columns`. The two version 1 reports also accept filters specific to each report. (L15–19)
- The additional reasons are `direct_payment_exempt`, `legacy_contract_exempt`, `mpu_taxable_basis_reduced` and `mpu_taxable_basis_exempt`. The Connect report `tax.transactions.itemized.2` includes `taxability_reason` by default but gives no list of possible values. (L91, L132–134, L170)
- Restricted API keys require **Tax Transaction Reports** permission to create and retrieve Tax report runs. (L176–178)

On November 7, 2026, the `tax.itemized_export.1` list of possible `taxability_reason` values ended with `merchant_override_nontaxable` (L91). On December 29, 2026, Stripe retained those values and listed four more (L91). Both captures show the same report IDs, run parameters, CSV defaults and restricted-key permission (L15–19, L21–174, L176–178).

Evidence — [[raw/stripe-reports-report-types-tax-2026-12-29|Tax report, December 29]] · Itemized tax transactions, L21–25 and L91. Compare Connect platform itemized tax transactions, L132–136 and L170.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide documented three Tax report types covering itemized transactions, jurisdiction-level summaries and Connect platform itemized transactions. It specified run parameters, CSV defaults and field meanings for each report, along with the permission required for restricted API keys.

## Key takeaways and detail locators

- All three reports required `interval_start` and `interval_end` and accepted `timezone`, `decimal_separator` and `columns`. Both version 1 exports also accepted `type`, `country` and `states`. `tax.itemized_export.1` additionally accepted `taxable`, `is_eu_vat_moss`, `tax_type` and `jurisdiction_key`. `tax.summarized_export.1` additionally accepted `currency`. The Connect report `tax.transactions.itemized.2` listed only the three shared optional parameters. (L15–19)
- In `tax.itemized_export.1`, the default `id` identified the triggering object and the default `tax_transaction_id` uniquely identified the tax transaction. Default columns included jurisdiction, line item, tax amount, taxable amount and transaction date. `tax_code`, `currency`, filing fields and `tax_rate` were optional columns. The decimal tax rate was rounded to eight places. (L21–30, L44–56, L78–97)
- The itemized export used the integration currency, which could differ from settlement and local filing currencies. For `not_supported`, `not_subject_to_tax` and `not_collecting`, `filing_currency` could be empty and `filing_exchange_rate` was not guaranteed. An empty filing currency meant empty filing amounts for tax, taxable sales and non-taxable sales. (L30, L44–48)
- `tax.summarized_export.1` grouped transactions by jurisdiction and jurisdiction level. Sales and collected tax aggregated `transaction` records only, while refunds aggregated `reversal` records only. Default `filing_tax_payable` represented collected tax minus refunded tax in the authority’s filing currency. Default columns included both currencies, sales and refund totals excluding tax, collected tax in transaction currency and the requested-timezone date range. The optional decimal `tax_rate` was rounded to six places. (L99–130)
- In `tax.transactions.itemized.2`, `id` identified the tax transaction. A line item could appear on several rows when multiple sales tax rates applied. Default columns included buyer-presented currency, filing currency, exchange rate, filing amounts, tax code and tax rate. (L132–154, L161–167)
- The Connect export distinguished the transaction commitment date in the requested timezone from the date used to determine tax rules and rates. For a credit note, `transaction_date` was the issue date and `tax_date` was the original transaction’s tax calculation date. (L165, L173)
- Restricted API keys required **Tax Transaction Reports** permission to request Tax reports. That permission allowed creation and retrieval of Tax report runs. (L176–178)

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-reports-report-types-tax-2026-12-29|December 29, 2026 · Tax report]]

- [[raw/stripe-reports-report-types-tax-2026-11-07|reports/report-types/tax · 2026-11-07]]
