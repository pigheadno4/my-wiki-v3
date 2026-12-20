---
title: "Stripe Subscriptions — Modify Subscriptions"
type: source
date_ingested: 2026-05-13
date_updated: 2026-12-01
original_format: webpage
raw_files:
  - "stripe-api-subscription-items-create-2026-11-07.md"
  - "stripe-subscriptions-modify-2026.md"
tags: [stripe, billing, subscriptions, prorations, pending-updates, modify]
---

## Summary

Hub page covering how to change existing subscriptions without canceling and recreating them. Key contribution: the billing-related vs non-billing updates distinction, and how discount changes interact with prorations in the same API call.

## Billing impacts

Two categories of subscription changes:

- **Billing-related updates** — create prorations and can generate invoices: changing prices, quantities, billing periods, adding or removing subscription items.
- **Non-billing updates** — apply immediately with no prorations: metadata, payment methods, tax settings, discount-only changes.

### Configuration updates

Metadata and payment method updates don't generate invoices even with `proration_behavior=always_invoice` because they don't change the amount owed for the current billing period.

### Discount-only changes

Updating coupons or promotion codes alone doesn't create proration invoice items — the new discount applies to the next invoice only.

**Mixed call behavior**: if you combine a discount change with a proration-triggering update (e.g. quantity change) in the same API call, Stripe calculates the proration using the **updated discount state**.

## November 2026 Subscription Item Create API

The [November 7 Create reference](https://docs.stripe.com/api/subscription_items/create) documents `POST /v1/subscription_items`. It requires the ID of an existing Subscription, adds a new item to that Subscription and leaves the other items in place. The parameter table lists `price` (an existing Price ID) and `price_data` (inline Price creation) as optional. Success returns the created Subscription Item, and failure raises an error (raw lines 5–7, 26–35, 79–82, 111–115 and 138–140).

For an update requiring payment with `collection_method=charge_automatically` (raw lines 96–109):

- `allow_incomplete` is the default since API version `2019-03-14`. Failed payment moves the Subscription to `past_due`, with automatic retries when configured. If payment requires action, Stripe sends `invoice.payment_action_required` and the integration handles the next action.
- `default_incomplete` moves the Subscription to `past_due` without attempting payment. Explicitly confirm the invoice's PaymentIntent. The resulting invoice has `auto_advance=false`.
- `error_if_incomplete` returns HTTP `402` on payment failure without applying the update. It cannot handle a payment requiring customer action and was the default before API version `2019-03-14`.
- `pending_if_incomplete` creates a pending update on payment failure and applies it only if payment later succeeds. See [[source-stripe-subscriptions-pending-updates]] for attributes and payment method limits.

`create_prorations` is the default and creates applicable items, with immediate invoicing only in qualifying cases. `always_invoice` invoices prorations immediately and `none` disables them for the request. `proration_date` calculates the amounts as of the given time and can match a preview (raw lines 117–130). See [[source-stripe-subscriptions-prorations]] for the separate guide.

The `2026-10-28.endive` secret-key fixture sends a Subscription, Price and quantity `2`. The response shows a created item with a test-mode recurring Price. It does not show a successful invoice payment (raw lines 9–77).

## Pending updates

For changes that automatically trigger a new invoice, use [pending updates](https://docs.stripe.com/billing/subscriptions/pending-updates.md) so that changes only apply if the new invoice is successfully paid.

## Use cases covered by sub-guides

| Topic | What it covers |
|---|---|
| Change billing period | Adjust billing date |
| Change prices | Upgrade / downgrade |
| Cancel | Manually cancel subscriptions |
| Pause payment | Temporarily stop collecting payments |
| Apply discounts | Coupons and promotion codes |
| Trial periods | Delay payments |
| Quantities | Multiple quantities of a product |
| Taxes | Stripe Billing + Stripe Tax |
| Payment methods | Allow/restrict payment methods per subscription |
| Prorations | Handle prorations for modified subscriptions |

## Related pages

- [[stripe-subscriptions]] — concept page
- [[stripe-subscriptions-coupons]] — discount / coupon behavior
- [[stripe]] — company page

## Raw Sources

- [[raw/stripe-api-subscription-items-create-2026-11-07|Create a Subscription Item API, captured 2026-11-07]]
- [[stripe-subscriptions-modify-2026]] — verbatim Stripe docs webpage
