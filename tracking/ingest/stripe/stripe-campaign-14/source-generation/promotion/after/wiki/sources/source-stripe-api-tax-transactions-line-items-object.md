---
title: "November 2026 Tax Transaction Line Item Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/transactions/line_items/object"
raw_files:
  - "stripe-api-tax-transactions-line-items-object-2026-11-07.md"
tags: [stripe, tax, api]
---

## Line item amounts and type

A `tax.transaction_line_item` records a sale or order line when `type=transaction`. When `type=reversal`, it represents a full or partial reversal of an earlier transaction. For a sale line, `quantity` is the number of units purchased. For a reversal line it is the quantity reversed, and the nullable `reversal` object contains information about what was reversed. The November capture links to expanded reversal fields but gives no nested field definitions here.

Both `amount` and `amount_tax` use the smallest currency unit. `amount_tax` is the tax calculated for the line. With `tax_behavior=inclusive`, `amount` already includes that tax. With the default `exclusive` behavior, the tax is calculated on top of `amount`. The line also has a custom `reference` and a `tax_code` ID, plus nullable `product` and `metadata`. A populated `product` identifies an existing Product.

## Example scope

The non-live object shows an exclusive sale line for one item with `amount=1499`, `amount_tax=148`, and `reversal=null`. Reversal amounts and the nested reversal object are outside the example.

## Related Pages

- [[stripe-tax#Payment Intents: Full Tax API|Stripe Tax · Full Tax API]] for calculation, reporting, and reversals.
- [[source-stripe-api-tax-transactions-object|Tax Transaction object]] for the parent transaction record.
- [[source-stripe-api-tax-transactions-create-reversal|Create a Tax Reversal]] for full and partial request controls.

## Raw Sources

- [[raw/stripe-api-tax-transactions-line-items-object-2026-11-07|November 2026 Tax Transaction Line Item object reference]]
