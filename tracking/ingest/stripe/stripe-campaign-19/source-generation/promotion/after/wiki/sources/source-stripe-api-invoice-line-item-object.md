---
title: "Stripe — Invoice Line Item object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoice-line-item/object"
raw_files:
  - "stripe-api-invoice-line-item-object-2026-11-07.md"
tags: [stripe, api-v1, invoices, line-items, billing, prorations]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes an Invoice Line Item as `line_item`. `amount` and the pre-discount, pre-tax `subtotal` are in the smallest currency unit. The nullable `invoice` identifies the containing Invoice and the nullable `parent` describes what generated the line (raw lines 50–62, 76–86 and 103–107).

## Discounts, metadata and period

Line-level discounts apply before invoice discounts. The reference says prorations are always `discountable=false`. For lines with `type=subscription`, `metadata` reflects current subscription metadata unless different metadata was set directly on the line after creation (raw lines 67–74 and 82–83).

The `period` describes the subscription period, the span from proration calculation to period end, or an invoice item's creation time or period, depending on the line origin. Revenue Recognition uses this period to recognize and defer revenue when enabled (raw lines 85–89).

- [[raw/stripe-changelog-2014-07-22-invoice-line-items-include-subscription-plans-quantities-2026-11-07]] — 2014-07-22 historical Stripe API change. Invoice line items now include subscription plans and quantities.

## Decimal quantity

The nullable integer `quantity` truncates the decimal precision and is planned for future deprecation. `quantity_decimal` is the nullable full-precision quantity, a non-negative decimal string with up to 12 decimal places. The reference gives no deprecation date. The non-live line fixture shows both fields and an invoice item parent (raw lines 9–48 and 97–101).

## Related

- [[stripe-subscriptions-invoices#Metadata propagation]] — subscription metadata context.
- [[stripe-subscriptions-prorations#Prorations and discounts]] — separate calculation and discount guidance.
- [[source-stripe-subscriptions-invoices#Bulk update draft invoice line items]] — operation-scoped rules for updating draft lines.

## Raw Sources

- [[raw/stripe-api-invoice-line-item-object-2026-11-07|Invoice Line Item object, captured 2026-11-07]]
