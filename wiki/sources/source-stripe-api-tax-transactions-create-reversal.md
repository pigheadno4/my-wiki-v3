---
title: "Stripe — Create a Tax Transaction reversal"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/transactions/create_reversal"
raw_files:
  - "stripe-api-tax-transactions-create-reversal-2026-11-07.md"
tags: [stripe, api-v1, stripe-tax, tax-transactions, reversals]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/tax/transactions/create_reversal`. It requires `mode`, `original_transaction` and a `reference` unique across all Tax Transactions, up to 500 characters. `full` reverses the original Tax Transaction. `partial` reverses the specified amounts. The documented return is a new Tax Transaction representing the reversal (raw lines 5–7, 11–23 and 86–119).

## Partial reversal inputs

For `mode=partial`, `flat_amount` is required when neither `line_items` nor `shipping_cost` is provided. It is a negative total including taxes, in the currency's smallest unit. The schema requires `line_items` when neither of the other two is supplied and requires `shipping_cost` when neither of its alternatives is supplied. These conditions leave combined-input handling unspecified (raw lines 88–95 and 105–115).

The `2026-10-28.endive` request illustrates a partial reversal with negative amounts and the original line item. The non-live fixture instead shows positive amounts, the original-style reference `myOrder_123`, `type=transaction` and `reversal=null`. It does not illustrate the stated reversal return or establish any refund payment (raw lines 11–23, 48–84 and 117–119).

## Related Pages

- [[stripe-tax#Payment Intents: Full Tax API]] — Custom tax calculation, recording and reversal context.
- [[source-stripe-api-tax-transactions-object]] — Transaction and reversal object fields.
- [[source-stripe-api-tax-transactions-line-items-object]] — Separate line-item fields.
- [[source-stripe-checkout-collect-taxes#Reversal]] — Dated custom Tax API reversal workflow.

## Raw Sources

- [[raw/stripe-api-tax-transactions-create-reversal-2026-11-07|Create a Tax Transaction reversal API, captured 2026-11-07]]
