---
title: "Stripe — Invoice Item object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoiceitems/object"
raw_files:
  - "stripe-api-invoiceitems-object-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-08-26-adds-frozen-fields-property-to-invoice-items-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-invoice-items-decimal-quantity-2026-11-07.md"
  - "stripe-changelog-clover-2025-12-15-expandable-price-details-price-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-invoice-pricing-configurations-2026-11-07.md"
  - "stripe-api-invoiceitems-object-2026-11-07.md"
tags: [stripe, billing, invoices, invoice-items, api]
---

## December 29, 2026 · The Invoice Item object

Read the Invoice Item’s returned `amount` in its specified `currency`. The December reference drops the multiplication formula and explicitly includes sandbox objects in `livemode=false`.

All `invoicing_rules` must be satisfied before Stripe can invoice the item. Updating a field listed in `frozen_fields` returns an error. For full precision, read `quantity_decimal`, a non-negative decimal string with up to 12 decimal places. Integer `quantity` truncates fractional precision and is marked for future deprecation.

On November 7, 2026, Stripe said `amount` should always equal `unit_amount * quantity` and described `livemode=false` for test mode (lines 52–53, 89–90). On December 29, 2026, Stripe retained the integer amount in the specified currency without the formula and described `livemode=false` for every non-live object, explicitly including sandboxes (lines 52–53, 89–90). Neither edit establishes a runtime change.

Evidence — [[raw/stripe-api-invoiceitems-object-2026-12-29|The Invoice Item object, December 29]] · Attributes, lines 52–56, 76–90 and 113–117

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] API reference describes the `invoiceitem` object. Its nullable, expandable `invoice` identifies the invoice it belongs to. The non-live example shows an item with no attached invoice. See [[source-stripe-api-invoice-line-item-object]] for the separate `line_item` schema and [[stripe-subscriptions-invoices#Adding charges to invoices]] for billing context (raw lines 9–42, 44–62 and 83–84).

- [[source-stripe-api-invoices-object#March 2025 Basil invoicing parent migration]] — 2025-03-31.basil reference. Typed parent relationships on Invoice, Invoice Item and Invoice Line Item.

- [[raw/stripe-changelog-dahlia-2026-05-27-invoice-item-proration-credited-items-2026-11-07]] — 2026-05-27.dahlia reference. Dated read-only credit proration attribution for Invoice Item readback.

- [[raw/stripe-changelog-endive-2026-09-30-invoice-items-proration-details-2026-11-07]] — 2026-09-30.endive reference. Dated Invoice Item credit proration attribution.

## Eligibility and frozen fields

Every `invoicing_rules` entry must be satisfied before the item is eligible for invoicing. An update to a field named in `frozen_fields` returns an error. The listed potential frozen fields are `discounts`, `pricing` and `quantity`. See raw lines 76–87 and the linked rules query for further field details.

- [[source-stripe-subscriptions-invoices#September 2026 Endive Invoice Item invoicing rules clearing]] — 2026-09-30.endive reference. Dated Invoice Item Update clearing and separate deferred credit behavior.

- [[raw/stripe-changelog-endive-2026-09-30-invoicing-rules-for-invoice-items-2026-11-07]] — 2026-09-30.endive reference. Dated Invoice Item invoicing rules and credit timing.

### August 2026 Dahlia Invoice Item frozen fields

The August 26, 2026 Dahlia changelog adds read-only `frozen_fields` on the Invoice Item object. Only items with derived values such as prorations have entries in the array. Stripe gives `discounts`, `pricing`, and `quantity` as possible values. Check the array before writing. Modifying a listed field returns HTTP 400 on [[source-stripe-subscriptions-invoices#Update an Invoice Item|Invoice Item Update]], [[source-stripe-subscriptions-invoices#Update a single draft invoice line item|Invoice Line Item Update]], and [[source-stripe-subscriptions-invoices#Bulk update draft invoice line items|bulk line-item Update]]. The REST addition is on the Invoice Item object. Direct REST uses `Stripe-Version: 2026-08-26.dahlia`. (Changelog raw lines 9–23 and 67–76.)

Stripe’s documented path to change a frozen value is to [[raw/stripe-api-invoiceitems-delete-2026-11-07|delete the Invoice Item]] and then [[source-stripe-subscriptions-invoices#Create an Invoice Item|recreate it]] with the new values. The capture gives no delete eligibility, invoice-state rules, exact error code, batch atomicity or replacement outcome. (Changelog raw lines 9–23.)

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

### December 2025 Clover expandable invoice Price details

The December 15, 2025 Clover release makes the nested Price reference expandable on Invoice Item and [[source-stripe-api-invoice-line-item-object#Overview|Invoice Line Item]] responses. The REST row gives the full path on both objects as `pricing.price_details.price` and changes the type from string to expandable Price. The prose abbreviates the path once as `price_details.price` and elsewhere as `pricing_details.price`. To include the [[source-stripe-api-prices-object|Price]] object instead of the ID-only response formerly documented, request expansion of `pricing.price_details.price` with its parent attributes when retrieving the relevant resource. See [[source-stripe-api-expanding-objects|the separate expansion reference]] for general syntax. (December changelog lines 9–25.)

The SDK change tables likewise show both object fields. The direct REST upgrade uses `Stripe-Version: 2025-12-15.clover`. This note describes retrieval, with no change to the separate March write path above. It gives no response fixture, list expansion prefix, missing Price handling or error contract. (Lines 27–78.)

### March 2026 Dahlia Invoice Item decimal quantity

The March 25, 2026 Dahlia changelog adds `quantity_decimal`, a decimal string with up to 12 places, for the listed Invoice Item and Invoice Line Item operations. If the request supplies a quantity, use either `quantity` or `quantity_decimal`. Supplying both in one request is invalid. Sending `quantity_decimal` also sets integer `quantity` to the truncated value. Stripe’s example sends `5.7` and sets `quantity` to `5`.

The REST table covers Invoice Item Create and Update, Invoice Line Item Update, Invoice Add Lines and Update Lines under `lines[]`, Invoice Create Preview under `invoice_items[]`, and both returned objects. See [[source-stripe-api-invoice-line-item-object#Decimal quantity|Invoice Line Item decimal readback]] and the separate [[source-stripe-subscriptions-invoices#Bulk add invoice line items|Invoice bulk line operations]].

The March changelog calls `quantity` deprecated but still available until a future breaking API version, while the November object reference above describes a future deprecation. The March direct REST upgrade uses `Stripe-Version: 2026-03-25.dahlia`. The changelog leaves the removal version, exact validation error, and monetary rounding unspecified. See [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

## Related

- [[source-stripe-subscriptions-invoices#Create an Invoice Item]] — draft attachment and pending items.
- [[source-stripe-api-invoiceitems-list]] — list pending or attached Invoice Items.

## Raw Sources

- [[raw/stripe-api-invoiceitems-object-2026-12-29|December 29, 2026 · The Invoice Item object]]

- [[raw/stripe-changelog-dahlia-2026-08-26-adds-frozen-fields-property-to-invoice-items-2026-11-07|August 26, 2026 Dahlia Invoice Item frozen fields changelog]]
- [[raw/stripe-changelog-dahlia-2026-03-25-invoice-items-decimal-quantity-2026-11-07|March 2026 Dahlia Invoice Item decimal quantity changelog]]
- [[raw/stripe-changelog-clover-2025-12-15-expandable-price-details-price-2026-11-07|December 15, 2025 Clover expandable invoice Price details changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-invoice-pricing-configurations-2026-11-07|March 31, 2025 Basil invoice item pricing changelog]]
- [[raw/stripe-api-invoiceitems-object-2026-11-07|Invoice Item object, captured 2026-11-07]]
