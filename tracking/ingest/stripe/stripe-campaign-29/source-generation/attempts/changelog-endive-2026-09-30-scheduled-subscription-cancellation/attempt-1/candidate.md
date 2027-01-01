---
title: "Stripe Subscriptions — Pending Updates"
type: source
date_ingested: 2026-11-08
date_updated: 2026-12-02
date_updated: 2026-12-03
canonical_url: https://docs.stripe.com/billing/subscriptions/pending-updates
original_format: webpage
raw_files:
  - "stripe-changelog-endive-2026-09-30-scheduled-subscription-cancellation-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-05-27-pending-subscription-update-metadata-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-05-27-pending-subscription-updates-discount-and-discounts-properties-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-07-29-item-level-discounts-for-pending-updates-2026-11-07.md"
  - "stripe-billing-subscriptions-pending-updates-2026-11-07.md"
  - "stripe-subscriptions-pending-updates-2026.md"
tags: [stripe, billing, subscriptions, pending-updates, payment-failure, webhooks]
---

## Summary

Stripe's pending updates normally defer an invoice-generating subscription change until payment succeeds. The November 7, 2026 capture states an exception: when a resumption attempt moves a paused subscription to `active` or `past_due`, Stripe applies a matching pending update even if payment fails. A populated `pending_update` means changes have not applied yet; it does not alone establish payment failure. This is documentation behavior, not proof of an individual account's eligibility or payment outcome.

> [!warning] Contradiction
> The May 13 capture describes payment success as an unconditional gate and a populated `pending_update` as failed payment. The November 7 capture qualifies both claims with the paused-subscription resumption exception and possible Billing with Payment Records processing. Use the invoice outcome and the applied event for dependent actions.

## When an update generates an invoice

The November guide lists first payment (for example trial end), a changed billing period, and a proration with `proration_behavior=always_invoice` as invoice triggers. Many other changes apply immediately without a `pending_update`; if no invoice is created, Stripe makes no payment attempt. Examples include payment-method, tax, and retry configuration, billing threshold adjustments, and setting `cancel_at_period_end=true`.

`add_invoice_items` alone, when no other part of the update independently creates an invoice, is in that non-invoicing group. In classic billing mode, `proration_behavior=always_invoice` creates an invoice, so that combination is excluded from the non-invoicing example. In flexible mode, the one-time charges remain pending even with `always_invoice`. Pending invoice items and the subscription's `pending_update` are distinct.

The May capture also names metadata changes and coupons or promotion codes for future invoices as examples of changes without a new invoice. Its November successor omits those examples from this section but lists metadata and discount fields among supported pending-update attributes. The list alone does not establish that a standalone change to one of these fields generates an invoice or pending update.

## Default behavior, prerequisites, and request

By default, Stripe applies subscription updates regardless of payment outcome on the new invoice; rollback after failure is manual. With `payment_behavior=pending_if_incomplete`, the payment gate normally applies, subject to the paused-resumption exception above. The guide requires `collection_method=charge_automatically` and a payment method on its supported list. That documentation list is not evidence every method is enabled for a particular account or customer.

Set `payment_behavior=pending_if_incomplete` on update subscription, create subscription item, or update subscription item calls. The May capture shows a Node.js update example; the November capture renders a cURL example. Both use `proration_behavior=always_invoice` for an invoice-generating price change. The change of example format does not establish removal of Node.js support.

```js
// May 13, 2026 documentation example, abbreviated
stripe.subscriptions.update(subId, {
  payment_behavior: 'pending_if_incomplete',
  proration_behavior: 'always_invoice',
  items: [{ id: subItemId, price: newPriceId }]
})
```

- [[source-stripe-api-subscriptions-update]] — Subscription Update API payment behavior and the separately scoped paused-resumption exception.

- [[source-stripe-api-subscription-items-delete#February 2026 Clover Subscription Item Delete payment behavior]] — 2026-02-25.clover reference. Dated payment behavior input and distinct proration scope on Subscription Item Delete.

## Observe and resolve a pending update

The returned Subscription object might not yet reflect an applied update. A failed card payment is one example in which it contains `pending_update`, including `expires_at`. More generally, a populated hash means the update has not applied yet, not necessarily that payment failed. Billing with Payment Records might still be processing a reported payment, so inspect payment outcome on the invoice before handling it as failure.

For a card decline, attach a new payment method and pay the generated invoice with the invoice pay endpoint. For required customer authentication, follow the `requires_action` flow. A successful payment marks the invoice `paid` and causes Stripe to apply the change. With Billing and Payment Records, those steps might finish in different API requests. Wait for `customer.subscription.pending_update_applied` before provisioning or other dependent actions. On repeated payment failure, the pending update retains its original expiry.

Stripe suspends invoices scheduled by `pending_invoice_item_interval` while `pending_update` is populated. Interval invoicing resumes after application, cancellation, or expiry.

- [[source-stripe-billing-scripts-item-handling]] — Separate Billing Scripts preview for item handling and invoice routing.

- [[source-stripe-billing-subscriptions-manage-fraud]] — November risk guidance on payment-gated changes and access.

## Cancel or replace

Void the invoice identified by `subscription.latest_invoice` to cancel a pending update. Updating a subscription with replacement values voids the previous invoice and creates a new invoice. Successful payment applies the most recent values; failure produces a new pending update and expiration.

## Supported attributes

The November guide lists these for the update-subscription endpoint: `expand`, `payment_behavior`, `proration_behavior`, `proration_date`, `billing_cycle_anchor`, `items` (`price`, `quantity`, `discounts`), `trial_end`, `trial_from_plan`, `metadata`, `discounts`, `cancel_at_period_end`, `coupon`, `promotion_code`, and `add_invoice_items`. Create/update subscription item supports `expand`, `payment_behavior`, `proration_behavior`, `proration_date`, `price`, `quantity`, and `discounts`. These are endpoint-specific lists in the pending-updates guide, not a claim that every standalone field change invoices or is held pending. Configuration changes are non-invoicing examples above.

- [[source-stripe-api-subscription-items-delete]] — The separate November Delete API lists `pending_if_incomplete` (Delete raw lines 64–65). The Pending Updates guide lists item Create and Update and leaves Delete coverage unresolved.

### May 2026 Dahlia pending subscription update metadata

The May 27, 2026 Dahlia changelog says Subscription Update and Subscription Item Update can include `metadata` with `payment_behavior=pending_if_incomplete`. The metadata is stored in `Subscription.pending_update.metadata`. When the pending update applies, Stripe merges it into the subscription’s metadata: it adds new keys, updates existing keys, and preserves unrelated keys. A successful retry after a failed payment is one example of applying the pending update. Stripe says the combination previously returned an error and callers omitting `metadata` are unaffected.

> [!warning] Subscription Item Update scope
> The changelog prose names Subscription and Subscription Item Update (raw line 9), while the REST and SDK tables list only the returned `Subscription.pending_update` field (raw lines 19–65). The November 7 Pending Updates guide lists `metadata` for Subscription Update and omits it from the Subscription Item Create/Update list (existing guide raw lines 118–147). These sources leave the item request scope unresolved.

The direct REST upgrade uses `Stripe-Version: 2026-05-27.dahlia`. The note supplies no metadata clearing rule or evidence that a standalone metadata change generates an invoice. See [[source-stripe-api-subscriptions-object#Payment defaults and related objects|Subscription readback]] and [[stripe-subscriptions-pending-updates#Supported attributes|pending update attributes]].

### May 2026 Dahlia pending subscription update discounts

The May 27, 2026 Dahlia release adds a `discount` hash and a `discounts` array to the [[source-stripe-api-subscriptions-object#Payment defaults and related objects|Subscription object]] under `pending_update`. It describes these as pending discount changes scheduled for the next billing cycle. When updating a subscription with `payment_behavior=pending_if_incomplete`, inspect the returned `pending_update` to see pending discount changes.

The REST change table lists the two response fields. It gives no new singular `discount` request parameter, precedence rule, or null and empty-array contract. The schedule wording describes intended changes. For application, use the payment, replacement, expiry and paused-resumption conditions in [[#Observe and resolve a pending update|the pending-update lifecycle]] and [[#Expiration and automatic removal|the expiration rules]]. The direct REST upgrade uses `Stripe-Version: 2026-05-27.dahlia`.

### July 2026 Dahlia pending update item-level discounts

The July 29, 2026 changelog adds support for item-level `discounts` with `payment_behavior=pending_if_incomplete` on Subscription Update and Subscription Item Create or Update. If payment fails or requires customer action, Stripe stores the item-level discount configuration in the Subscription’s `pending_update` hash. For failed payment, the changelog describes keeping the configuration until payment completes or expiry if no successful payment is made in 23 hours. See [[source-stripe-subscriptions-pending-updates#Expiration and automatic removal|Expiration and automatic removal]] for the separately dated guide’s expiry rules. (Changelog raw lines 9–15.)

Direct REST uses `Stripe-Version: 2026-07-29.dahlia`. The capture gives no nested discount response schema, precedence with subscription-level discounts, event order or worked application after successful payment. (Changelog raw lines 9–26.)

### September 2026 Endive scheduled subscription cancellation

The September 30, 2026 Endive changelog supports passing `cancel_at_period_end` on [[source-stripe-api-subscriptions-update#Proration and payment|Subscription Update]] with `payment_behavior=pending_if_incomplete`. The combination previously returned an error. If the Invoice payment fails or needs customer action, Stripe stores the setting under `pending_update`. The [[source-stripe-api-subscriptions-object#Payment defaults and related objects|Subscription object]] adds nullable Boolean `pending_update.cancel_at_period_end`. In this payment-gated flow, a successful Invoice payment applies the update. A requested cancellation then takes effect at the end of the current billing period (changelog raw lines 9–25).

A later update with a conflicting `cancel_at_period_end` value expires the existing pending update. Direct REST uses `Stripe-Version: 2026-09-30.endive` for the upgrade. This note leaves the old error code, expiry interval, unset-value representation, and event sequence unspecified. See the separate [[#When an update generates an invoice|invoice triggers]] and [[#Summary|paused-resumption qualification]] for their own scope (changelog raw lines 13–17 and 69–78).

## Expiration and automatic removal

The `expires_at` time is the first trial end or earliest subscription-item current-period end if one falls within 23 hours of the update request; otherwise it is 23 hours after the request. The May prose spells this `expired_at`, while its JSON example and the November prose use `expires_at`.

Stripe also voids the invoice and removes the pending update if a billing threshold is reached or a linked subscription schedule enters a new phase. A later update with `billing_cycle_anchor`, a nonempty `items` list, `trial_end`, or `trial_from_plan=true` removes it even when values match. Conflicting discount or cancellation updates can also remove it: `discounts`, legacy `coupon` or `promotion_code`, `cancel_at_period_end`, or `cancel_at`. For discount conflicts, Stripe compares discount IDs and order; resubmitting even the same coupon or promotion code creates a new discount, while reusing the same discount IDs in the same order does not conflict.

- [[source-stripe-subscriptions-pending-updates#July 2026 Dahlia pending update item-level discounts]] — 2026-07-29.dahlia reference. Dated pending update item discounts and separate expiration behavior.

## Events and schedules

The same event names apply to Customer objects and customer-configured Account objects: `customer.subscription.updated` to inspect changes, `customer.subscription.pending_update_applied` to confirm application before dependent actions, and `customer.subscription.pending_update_expired` for expiry or automatic void. A schedule phase change discards the pending update and voids its invoice; retry after that transition if needed.

## Metered usage and existing invoice items

The pending-update invoice bills outstanding metered usage. If the pending update expires unpaid, that usage is discarded and is not billed on later invoices. Usage reported between creation of a pending update that removes a metered price and payment of its invoice is also disregarded; the November guide qualifies that flexible billing charges usage when removing the metered price.

Existing pending invoice items have separate inclusion rules. In flexible mode, update invoices normally include eligible pending items, but `payment_behavior=pending_if_incomplete` excludes pre-existing pending items, even on billing-cycle-anchor reset, leaving them pending. In classic mode, anchor-reset invoices include eligible pending items; other `always_invoice` update invoices exclude them when the update itself produces invoice items such as prorations.

## Related pages

- [[stripe-subscriptions-pending-updates]] — concept page
- [[stripe-subscriptions-prorations]] — proration behavior options
- [[stripe-subscriptions]] — concept page
- [[stripe]] — company page

## Raw Sources

- [[raw/stripe-changelog-endive-2026-09-30-scheduled-subscription-cancellation-2026-11-07|September 30, 2026 Endive scheduled Subscription cancellation changelog]]
- [[raw/stripe-changelog-dahlia-2026-05-27-pending-subscription-update-metadata-2026-11-07|May 2026 pending subscription update metadata changelog]]
- [[raw/stripe-changelog-dahlia-2026-05-27-pending-subscription-updates-discount-and-discounts-properties-2026-11-07|May 2026 pending subscription update discounts changelog]]
- [[raw/stripe-changelog-dahlia-2026-07-29-item-level-discounts-for-pending-updates-2026-11-07|July 29, 2026 Dahlia pending update item-level discounts changelog]]
- [[stripe-billing-subscriptions-pending-updates-2026-11-07]] — Stripe guide captured November 7, 2026
- [[stripe-subscriptions-pending-updates-2026]] — Stripe guide captured May 13, 2026
