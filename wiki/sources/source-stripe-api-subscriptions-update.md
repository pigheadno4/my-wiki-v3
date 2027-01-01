---
title: "Stripe — Update a Subscription"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/subscriptions/update"
raw_files:
  - "stripe-api-subscriptions-update-2026-11-07.md"
tags: [stripe, api-v1, billing, subscriptions, prorations, managed-payments]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/subscriptions/{id}` and returns the updated [[stripe-subscriptions|Subscription]] on success. Price and quantity changes generally prorate. The introduction names a changed interval, a free-to-paid change and a trial start or end as exceptions to the usual absence of an immediate charge or billing-date change. In the changed-interval case it says `none` suppresses unused-time credits while immediate billing and the date reset still occur. Frequent quantity updates can be rate-limited. See the separate [[source-stripe-subscriptions-billing-mode-compare|billing mode comparison]] for mode-specific cases (raw lines 5–23, 40–47 and 185–187).

## Proration and payment

`always_invoice` creates and invoices prorations immediately and attempts payment. The opening example describes `create_prorations` leaving items for later billing, while the parameter description says immediate invoicing occurs under certain conditions. `create_prorations` is the default, `none` disables prorations for the request, and `proration_date` can match [[source-stripe-api-invoices-create-preview|a preview's calculation time]]. `billing_cycle_anchor[type]=now` resets the anchor to the current UTC time and `unchanged` preserves it (raw lines 19–21, 197–198 and 289–302).

When an automatically collected update requires payment (raw lines 268–281 and 316–318):

- `allow_incomplete` is the default since API version `2019-03-14`. Failure moves the Subscription to `past_due`, with retries when configured. Customer action triggers `invoice.payment_action_required`.
- `default_incomplete` sets `past_due` without attempting payment. Confirm the invoice PaymentIntent explicitly. Its invoice has `auto_advance=false`.
- `error_if_incomplete` returns HTTP `402` on payment failure and leaves the change unapplied. It also errors for payments requiring customer action. It was the default before API version `2019-03-14`.
- `pending_if_incomplete` stages an update on payment failure and describes application when payment later succeeds, subject to supported attributes and methods. The [[source-stripe-subscriptions-pending-updates|November Pending Updates guide]] says Stripe applies a matching pending update even if payment fails when a resumption attempt moves a paused Subscription to `active` or `past_due` (guide raw line 28).

- [[raw/stripe-changelog-2019-03-14-subscriptions-successfully-created-first-payment-fails-2026-11-07]] — 2019-03-14 archived Stripe API reference. Subscription creation on initial payment failure.

- [[raw/stripe-changelog-2018-05-21-changing-subscription-new-plan-extends-trial-2026-11-07]] — May 2018 archived plan switch with explicit `trial_from_plan=true` grants the new Plan’s full trial period without subtracting time already served.

- [[source-stripe-subscriptions-billing-cycle#September 2026 Endive polymorphic subscription billing cycle anchor]] — 2026-09-30.endive reference. Dated subscription Update and Invoice Preview billing cycle anchor inputs.

- [[source-stripe-subscriptions-pending-updates#September 2026 Endive scheduled subscription cancellation]] — 2026-09-30.endive reference. Dated scheduled cancellation and pending update boundaries.

## Discounts, billing and saved payment methods

A populated `discounts` array replaces existing discounts. Omission or an empty array leaves them in place, and an empty string clears them. `pause_collection` leaves the Subscription status unchanged. Prebilling through `billing_schedules` requires flexible billing and API `2026-05-27.dahlia` or later. Setting `application_fee_percent` requires a platform making the request on a connected account (raw lines 191–201, 246–248 and 265–266).

`default_payment_method` and `default_source` must belong to the associated Customer, and the Source must be chargeable. The PaymentMethod takes precedence. If neither is set, Stripe uses the Customer's invoice default PaymentMethod or default Source. For Subscriptions created by Checkout Sessions with Managed Payments enabled, this API cannot directly update `default_payment_method`. Customers can update it through the Customer Portal (raw lines 233–237).

The `2026-10-28.endive` secret-key fixture changes metadata. Its non-live response illustrates an `active` Subscription, with no observed proration or payment outcome (raw lines 25–47 and 153–183).

- [[raw/stripe-changelog-2018-07-27-subscriptions-no-longer-support-modifying-source-2026-11-07]] — 2018-07-27 archived Stripe API reference. Subscription payment source update restrictions.

- [[source-stripe-subscriptions-invoices#June 2026 Dahlia subscription invoice descriptions, footers and custom fields]] — 2026-06-24.dahlia reference. Dated Subscription settings for invoice presentation.

## Related Pages

- [[source-stripe-subscriptions-modify]] — Modification workflow and separate Item APIs.
- [[source-stripe-subscriptions-prorations]] — Proration and invoice timing.
- [[source-stripe-subscriptions-prebilling]] — Prebilling use cases.
- [[source-stripe-managed-payments-setup]] — Separately scoped Managed Payments Checkout setup.
- [[source-stripe-managed-payments-how-it-works#Checkout, tax, and Link]] — Separate Managed Payments Checkout restrictions, including default payment method updates.
- [[source-stripe-subscriptions-pause-payment]] — Collection pause.

## Raw Sources

- [[raw/stripe-api-subscriptions-update-2026-11-07|Update a Subscription API, captured 2026-11-07]]
