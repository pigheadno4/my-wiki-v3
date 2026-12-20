---
title: "Stripe — Delete a Subscription Item"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/subscription_items/delete"
raw_files:
  - "stripe-changelog-clover-2026-02-25-subscription-item-deletion-payment-behavior-control-2026-11-07.md"
  - "stripe-api-subscription-items-delete-2026-11-07.md"
tags: [stripe, api-v1, subscriptions, subscription-items, prorations]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `DELETE /v1/subscription_items/{id}` with a required item ID. Deleting the item leaves the parent [[stripe-subscriptions|Subscription]] in place. `clear_usage` deletes all usage for the item and is allowed only when the current plan is `metered`. Success returns the item with a deleted flag. Deleting an already deleted item is a documented example of an error (raw lines 5–7, 28–32, 44–50 and 82–84).

## Payment and proration

When the update requires payment on a Subscription with `collection_method=charge_automatically`, `allow_incomplete` is the default since API version `2019-03-14`. On payment failure it moves the Subscription to `past_due`, with retries when configured. It uses `invoice.payment_action_required` when customer action is needed. `default_incomplete` moves the Subscription to `past_due` without attempting payment and requires explicit confirmation of the invoice's PaymentIntent. Its invoice has `auto_advance=false`. `error_if_incomplete` returns HTTP `402` on payment failure without applying the update. It was the default before that version and errors for payments requiring customer action. `pending_if_incomplete` creates a pending update on payment failure and applies it only if payment succeeds later, for supported fields and methods (raw lines 52–65).

The Delete API lists `pending_if_incomplete` (Delete raw lines 64–65). The separate [[source-stripe-subscriptions-pending-updates#Supported attributes|November Pending Updates guide]] names Subscription Update and Subscription Item Create and Update in its operation and attribute passages. Supported inputs and payment methods for Item Delete remain unresolved (guide raw lines 61–63 and 139–147).

`create_prorations` is the default and creates applicable proration items. Immediate invoicing depends on the conditions described by Stripe. `always_invoice` invoices prorations immediately, and `none` disables them for the request. `proration_date` can match a preview's calculation time (raw lines 67–80).

The `2026-10-28.endive` secret-key fixture sets up a separate item, then shows `deleted=true`. This receipt illustrates item deletion and supplies no invoice payment outcome (raw lines 9–42).

- [[source-stripe-usage-based-billing-manage-setup#November 2026 manage billing setup]] — November usage-based Billing guide for invoice inclusion and usage retention when an item is removed.

### February 2026 Clover Subscription Item Delete payment behavior

The February 25, 2026 Clover changelog adds `payment_behavior` to Subscription Item Delete. Set `payment_behavior=pending_if_incomplete` to stage deletion as a pending update when the change would generate an invoice that requires payment. Stripe describes this as a way to defer item removal until payment confirmation and says deletion was previously immediate only (changelog raw lines 9–21).

The direct REST upgrade uses `Stripe-Version: 2026-02-25.clover`. See the separately scoped [[source-stripe-subscriptions-pending-updates#Default behavior, prerequisites, and request|Pending Updates guide]] and [[stripe-index#Stripe API changelog navigation|release navigation]]. The February note leaves the Delete-specific field and payment-method matrix unspecified (changelog raw lines 65–74).

## Related Pages

- [[source-stripe-subscriptions-modify]] — Existing subscription modifications.
- [[source-stripe-subscriptions-prorations]] — Proration decisions and preview.
- [[source-stripe-subscriptions-pending-updates]] — Conditional invoice-based updates.
- [[source-stripe-subscriptions-cancel]] — Parent Subscription cancellation.

## Raw Sources

- [[raw/stripe-changelog-clover-2026-02-25-subscription-item-deletion-payment-behavior-control-2026-11-07|February 25, 2026 Clover Subscription Item Delete payment behavior changelog]]
- [[raw/stripe-api-subscription-items-delete-2026-11-07|Delete a Subscription Item API, captured 2026-11-07]]
