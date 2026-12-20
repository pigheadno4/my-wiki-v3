---
title: "Stripe Billing Scripts for Subscription Invoice Item Handling"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/scripts/item-handling"
raw_files:
  - "stripe-billing-scripts-item-handling-2026-11-07.md"
tags: [stripe, billing, scripts, subscription-invoices, pending-updates]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide documents the account-level [[stripe-billing-scripts|recurring item-handling extension]]. Its methods run in order (raw lines 25–33 and 229–235).

1. `beforeItemCreation` chooses whether to create or skip each keyed item.
2. `filterItems` selects which remaining items to invoice and leaves omitted items pending.
3. `groupItems` groups selected items across invoices and is skipped for preview invoices.

An invalid result, exception or timeout defaults to standard functionality for the affected operation. Individual customers and subscriptions cannot have different scripts. `filterItems` excludes one-off invoices with `pending_invoice_items_behavior=include`. Eligible Checkout Sessions creating v1 Subscriptions invoke only `beforeItemCreation`. Sessions with an attached billing cadence or any v2 subscription action invoke none of the item-handling methods (raw lines 19–23 and 58–65).

## Validation and example differences

`beforeItemCreation` and `groupItems` must cover every input key. The cap is four supplementary invoices (raw lines 811–817).

> [!warning] Contradiction
> The TypeScript type and examples use `doNotCreate` and `invoice`; the type also gives an `other` fallback (raw lines 393–408 and 410–425). The separate validation section lists only `do_not_create` or `invoice` (raw line 816). The capture leaves the exact accepted enum and `other` behavior unresolved.
>
> The grouping example asks for exactly one `setsLatestInvoice=true` group (raw lines 220–227), while the output field description permits up to one and creates an empty latest invoice if none is selected (raw line 775). Use the separate descriptions for example and output contract. None establish a tested result.

## Grouping and subscription status

The guide documents a setting to resolve Subscription status from the latest invoice or from all invoices. For updates using `payment_behavior=pending_if_incomplete`, paying the latest-group invoice applies the update. With the most-recent-invoice setting, additional invoices do not affect Subscription status after application. With the all-invoices setting, the updated Subscription remains `past_due` until every invoice created by the update is paid (raw lines 833–847).

- [[source-stripe-invoicing-group-line-items#November 2026 invoice line grouping with CEL]] — Invoice rendering line grouping, expression rules and dated scope.

## Related Pages

- [[stripe-billing-scripts]] — Script execution and extension types.
- [[stripe-subscriptions-invoices]] — Standard Subscription invoicing.
- [[stripe-subscriptions-prorations]] — Standard proration behavior.
- [[source-stripe-subscriptions-pending-updates]] — Pending Subscription update conditions.
- [[source-stripe-billing-scripts-stripe-authored-invoice-item-creation-and-routing]] — Prebuilt supplementary invoices and related scripts.

## Raw Sources

- [[raw/stripe-billing-scripts-item-handling-2026-11-07|Stripe guide captured November 7, 2026]]
