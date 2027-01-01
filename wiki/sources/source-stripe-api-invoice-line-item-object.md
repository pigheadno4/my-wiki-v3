---
title: "Stripe — Invoice Line Item object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoice-line-item/object"
raw_files:
  - "stripe-api-invoice-line-item-object-2026-12-29.md"
  - "stripe-api-invoice-line-item-object-2026-11-07.md"
tags: [stripe, api-v1, invoices, line-items, billing, prorations]
---

## December 29, 2026 · The Invoice Line Item object

Invoice Line Item `metadata` reflects current subscription metadata when `parent.type` is `subscription_item_details` and `parent.subscription_item_details.invoice_item` is null, unless the line was directly updated with different metadata after creation. The December reference resolves the earlier ambiguity about which lines inherit subscription metadata.

- Check the nullable `parent` before testing both metadata conditions.
- Interpret `livemode=false` as non-live, including sandbox objects.

On November 7, 2026, the reference used `type=subscription` for metadata inheritance and described `livemode=false` for test mode (lines 79–83). On December 29, 2026, it specifies `parent.type=subscription_item_details` with `parent.subscription_item_details.invoice_item` null and explicitly includes sandboxes among non-live objects (lines 79–83). The direct metadata override exception is unchanged.

Evidence — [[raw/stripe-api-invoice-line-item-object-2026-12-29|The Invoice Line Item object, December 29]] · Attributes, lines 79–86

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes an Invoice Line Item as `line_item`. `amount` and the pre-discount, pre-tax `subtotal` are in the smallest currency unit. The nullable `invoice` identifies the containing Invoice and the nullable `parent` describes what generated the line (raw lines 50–62, 76–86 and 103–107).

- [[source-stripe-api-invoices-object#March 2025 Basil invoicing parent migration]] — 2025-03-31.basil reference. Typed parent relationships on Invoice, Invoice Item and Invoice Line Item.

- [[source-stripe-api-invoiceitems-object#December 2025 Clover expandable invoice Price details]] — 2025-12-15.clover reference. Dated expandable nested Price in Invoice Item and Invoice Line Item readback.

- [[raw/stripe-changelog-clover-2025-12-15-invoice-line-item-subtotal-2026-11-07]] — 2025-12-15.clover reference. Dated Invoice Line Item subtotal and amount distinction.

## Discounts, metadata and period

Line-level discounts apply before invoice discounts. The reference says prorations are always `discountable=false`. For lines with `type=subscription`, `metadata` reflects current subscription metadata unless different metadata was set directly on the line after creation (raw lines 67–74 and 82–83).

> [!warning] Contradiction
> The November metadata prose still uses top-level type=subscription. The Basil REST change lists top-level type as removed. Its typed parent guards identify provenance, while the effect on metadata inheritance remains open. See [[source-stripe-api-invoices-object#March 2025 Basil invoicing parent migration]].

The `period` describes the subscription period, the span from proration calculation to period end, or an invoice item's creation time or period, depending on the line origin. Revenue Recognition uses this period to recognize and defer revenue when enabled (raw lines 85–89).

- [[raw/stripe-changelog-2014-07-22-invoice-line-items-include-subscription-plans-quantities-2026-11-07]] — 2014-07-22 historical Stripe API change. Invoice line items now include subscription plans and quantities.

- [[raw/stripe-changelog-2014-11-20-invoice-items-reflect-subscription-metadata-2026-11-07]] — November 2014 archived Subscription metadata on an Invoice Item of `type=subscription`.

- [[raw/stripe-changelog-2015-04-07-updates-ending-periods-prorated-invoice-line-items-2026-11-07]] — 2015-04-07 historical Stripe API note. Updates how ending periods are calculated on prorated invoice line items.

- [[raw/stripe-changelog-2017-12-14-invoice-line-items-must-set-description-2026-11-07]] — December 2017 archived populated Invoice Line Item `description`, including subscription-generated lines. The separately dated November 2026 object schema lists a nullable `description` (raw lines 64–65).

- [[raw/stripe-changelog-2018-05-21-invoice-line-items-have-unique-ids-cannot-use-subscription-2026-11-07]] — 2018-05-21 archived Stripe API reference. Invoice Line Item identity and historical Subscription ID change.

- [[raw/stripe-changelog-2018-10-31-descriptions-invoice-line-items-character-limit-2026-11-07]] — 2018-10-31 archived Stripe API reference. Invoice Line Item description length.

- [[raw/stripe-changelog-2019-12-03-standardizes-invoice-line-item-ids-2026-11-07]] — 2019-12-03 archived Stripe API reference. Invoice Line Item ID formatting and response scope.

- [[source-stripe-api-invoices-object#October 2024 Acacia pre-tax credit reporting]] — 2024-10-28.acacia reference. Invoice total_pretax_credit_amounts and Invoice Line Item pretax_credit_amounts.

- [[source-stripe-api-invoices-object#March 2025 Basil invoice and credit note tax migration]] — 2025-03-31.basil reference. Invoice and Credit Note aggregate totals and line tax migration.

- [[source-stripe-subscriptions-billing-mode#September 2025 Clover itemized proration discounts]] — 2025-09-30.clover reference. Dated Billing Mode proration discount representation on invoice surfaces.

## Decimal quantity

The nullable integer `quantity` truncates the decimal precision and is planned for future deprecation. `quantity_decimal` is the nullable full-precision quantity, a non-negative decimal string with up to 12 decimal places. The reference gives no deprecation date. The non-live line fixture shows both fields and an invoice item parent (raw lines 9–48 and 97–101).

- [[source-stripe-api-invoiceitems-object#March 2026 Dahlia Invoice Item decimal quantity]] — 2026-03-25.dahlia reference. Dated Invoice Item decimal-quantity inputs and readback compatibility.

## Related

- [[stripe-subscriptions-invoices#Metadata propagation]] — subscription metadata context.
- [[stripe-subscriptions-prorations#Prorations and discounts]] — separate calculation and discount guidance.
- [[source-stripe-subscriptions-invoices#Bulk update draft invoice line items]] — operation-scoped rules for updating draft lines.

- [[source-stripe-api-invoiceitems-object#March 2025 Basil invoice item pricing migration]] — 2025-03-31.basil reference. Polymorphic pricing fields and separate writes and readback.

## Raw Sources

- [[raw/stripe-api-invoice-line-item-object-2026-12-29|December 29, 2026 · The Invoice Line Item object]]

- [[raw/stripe-api-invoice-line-item-object-2026-11-07|Invoice Line Item object, captured 2026-11-07]]
