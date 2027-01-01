---
title: "Stripe — Invoice Item object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoiceitems/object"
raw_files:
  - "stripe-changelog-basil-2025-03-31-invoice-pricing-configurations-2026-11-07.md"
  - "stripe-api-invoiceitems-object-2026-11-07.md"
tags: [stripe, billing, invoices, invoice-items, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] API reference describes the `invoiceitem` object. Its nullable, expandable `invoice` identifies the invoice it belongs to. The non-live example shows an item with no attached invoice. See [[source-stripe-api-invoice-line-item-object]] for the separate `line_item` schema and [[stripe-subscriptions-invoices#Adding charges to invoices]] for billing context (raw lines 9–42, 44–62 and 83–84).

- [[source-stripe-api-invoices-object#March 2025 Basil invoicing parent migration]] — 2025-03-31.basil reference. Typed parent relationships on Invoice, Invoice Item and Invoice Line Item.

## Eligibility and frozen fields

Every `invoicing_rules` entry must be satisfied before the item is eligible for invoicing. An update to a field named in `frozen_fields` returns an error. The listed potential frozen fields are `discounts`, `pricing` and `quantity`. See raw lines 76–87 and the linked rules query for further field details.

## Amount, discounts and quantity

Item discounts apply before invoice discounts, and prorations are always `discountable=false`. `net_amount` is after discounts and before credits and taxes. It is null when `discountable=true`. Item `tax_rates` override invoice defaults for that item (raw lines 70–74, 95–96 and 119–120).

Integer `quantity` truncates decimal precision and is marked for future deprecation. Read full precision from `quantity_decimal`, which is a non-negative decimal string with up to 12 places. The captured `amount` description refers to `unit_amount * quantity`, while the sample pricing shows `unit_amount_decimal`; this capture does not give a fractional rounding rule (raw lines 28–38, 52–53 and 113–117).

- [[source-stripe-subscriptions-billing-mode#September 2025 Clover itemized proration discounts]] — 2025-09-30.clover reference. Dated Billing Mode proration discount representation on invoice surfaces.

### March 2025 Basil invoice item pricing migration

The March 31 release pins `Stripe-Version: 2025-03-31.basil` and moves Invoice Item and Invoice Line Item price data into polymorphic `pricing`. For reads, the note replaces `invoice_item.price.id` with `invoice_item.pricing.price_details.price` after checking `pricing.type=price_details`. Read unit amounts from `pricing.unit_amount_decimal`. For Invoice Item Create and Update, the note instead directs callers to write `pricing.price` in place of `price` and use the `unit_amount_decimal` request parameter in place of `unit_amount` (changelog raw lines 9–23, 100–107).

| REST surface | Changelog delta |
| --- | --- |
| Invoice Item object | Adds `pricing`. Removes `plan`, `price`, `unit_amount` and `unit_amount_decimal` at top level. |
| Invoice Line Item object | Adds `pricing`. The REST object row lists `plan` and `price` removed. |
| Invoice Item Create and Update | Adds `pricing`. Removes `price` and `unit_amount`. |
| Invoice Add Lines and Update Lines, and Invoice Line Item Update | Adds `pricing` and removes `price`. For both bulk operations, the fields are on `lines[]`. |

The REST table labels the Add Lines entries `Invoice#add_lines.lines[]` but links them to the single line Update reference. Use the label for the historical scope and the dedicated [[source-stripe-subscriptions-invoices#Bulk add invoice line items|Bulk Add Lines reference]] for the operation. SDK bindings have separate tables (changelog raw lines 27–96).

The November Invoice Item example above illustrates nested `pricing`, while its `amount` description still refers to `unit_amount * quantity`. That description establishes neither a top-level legacy field nor a fractional rounding rule (Invoice Item object raw lines 28–38, 52–53, 104–105). See [[source-stripe-api-invoice-line-item-object|Invoice Line Item object]] and [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

## Related

- [[source-stripe-subscriptions-invoices#Create an Invoice Item]] — draft attachment and pending items.
- [[source-stripe-api-invoiceitems-list]] — list pending or attached Invoice Items.

## Raw Sources

- [[raw/stripe-changelog-basil-2025-03-31-invoice-pricing-configurations-2026-11-07|March 31, 2025 Basil invoice item pricing changelog]]
- [[raw/stripe-api-invoiceitems-object-2026-11-07|Invoice Item object, captured 2026-11-07]]
