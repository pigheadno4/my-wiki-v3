---
title: "Stripe — Invoice Item object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoiceitems/object"
raw_files:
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

## Related

- [[source-stripe-subscriptions-invoices#Create an Invoice Item]] — draft attachment and pending items.
- [[source-stripe-api-invoiceitems-list]] — list pending or attached Invoice Items.

## Raw Sources

- [[raw/stripe-api-invoiceitems-object-2026-11-07|Invoice Item object, captured 2026-11-07]]
