---
title: "Stripe — Query tax data"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/query-tax-data"
raw_files:
  - "stripe-data-query-tax-data-2026-11-07.md"
tags: [stripe, stripe-tax, sigma, data-pipeline, reporting]
---

## November 2026 Stripe Tax data queries

The November 7 [[stripe]] guide uses `tax_transactions` as the Sigma and Data Pipeline starting point for reporting [[stripe-tax|Stripe Tax]] liability. Each row represents a recorded transaction or reversal. The guide describes a one-to-one relationship with the original source object and recommends joining non-tax tables with `source_id` and `source_type`. Its printed invoice example joins only on `source_id`. Transaction and line-item metadata each use a separate key-value table (raw lines 9–13, 69–108 and 193–203).

### Item and jurisdiction amounts

- Line items and shipping costs live in separate tables and both contribute to liability. Join either item's `tax_code` to `tax_codes.id` for its description. Item `amount` includes tax for `inclusive` behavior and excludes it for `exclusive` behavior. Item `amount_tax` is the tax liability. Examples use minor units, and integration currency can differ from presentment and settlement currencies (raw lines 9–13 and 110–191).
- An item can have multiple jurisdiction rows. The taxable and non-taxable bases can repeat across jurisdictions, so summing those bases does not reliably recover the item amount. Summing the jurisdiction `amount_tax` values in the item's integration currency reconciles to the item tax (raw lines 205–223 and 227–295).
- Keep the two denomination fields separate. Group `amount_taxable`, `amount_non_taxable` and `amount_tax` by `currency`. Group `filing_amount_taxable`, `filing_amount_non_taxable` and `filing_amount_tax` by `filing_currency` (raw lines 213–223 and 397–425).

### Reporting examples

The monthly liability example combines line items and shipping, groups by `posted_at` month and integration currency, and subtracts `amount_tax` from inclusive amounts for sales excluding tax. The itemized jurisdiction template joins the transaction, item, jurisdiction and code tables. It uses the previous month's `posted_at` window and excludes US country-level jurisdiction rows to resemble the Tax itemized export. The examples are configurable SQL and illustrative output (raw lines 301–362 and 364–462).

## Related Pages

- [[source-stripe-api-tax-transactions-object#Transaction type and fields|Operational Tax Transaction object]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-query-tax-data-2026-11-07|November 2026 capture]]
