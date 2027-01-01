---
title: "Stripe — Subscription object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/subscriptions/object"
raw_files:
  - "stripe-api-subscriptions-object-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-03-25-adds-new-cancellation-reason-subscription-test-retention-policy-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-deprecate-subscription-current-period-start-and-end-2026-11-07.md"
  - "stripe-api-subscriptions-object-2026-11-07.md"
tags: [stripe, api-v1, billing, subscriptions, invoices]
---

## December 29, 2026 · The Subscription object

The Stripe `Subscription` object now documents nullable `collection_details` for collection issues that require attention. The `livemode` description explicitly includes sandbox objects among those with `false`.

Read `collection_details` when present. Use `livemode` to distinguish live from non-live objects, since `false` alone cannot distinguish a sandbox from test mode.

On November 7, 2026, the attribute list went directly from `cancellation_details` to `collection_method`, and `livemode=false` was described for test mode (lines 182–186 and 235–236). On December 29, 2026, the reference adds nullable `collection_details` and describes `livemode=false` for all non-live objects, explicitly including sandboxes (lines 182–189 and 238–239).

Evidence — [[raw/stripe-api-subscriptions-object-2026-12-29|The Subscription object, December 29]] · Attributes, lines 185–189, 200–204 and 238–239

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] API reference describes the [[stripe-subscriptions|Subscription]] object, its items, billing anchor, payment defaults and lifecycle. The UTC `billing_cycle_anchor` aligns future billing dates. For a Subscription canceled using `cancel_at_period_end`, `canceled_at` records the most recent update request, while the transition to `canceled` occurs at period end. `ended_at` records when an ended Subscription ended (raw lines 158–180 and 223–230).

- [[source-stripe-adaptive-pricing#March 2026 Dahlia Adaptive Pricing Subscription currency]] — 2026-03-25.dahlia reference. Dated Subscription currency and presentment reporting.

### March 2025 Basil subscription item periods

The March 31 release uses `Stripe-Version: 2025-03-31.basil`. Its REST table removes `current_period_start` and `current_period_end` from the Subscription object and adds both fields to the Subscription Item object. For reads through a Subscription, Stripe directs integrations to use each item’s fields under `items.data`. See the separate [[source-stripe-api-subscription-items-object#Overview|Subscription Item object reference]] (changelog raw lines 9–18, 24–29, 79–86).

For `customer.subscription.updated` webhooks, the release says `previous_attributes` now includes changes to an item’s billing period. For price or quantity changes, the note gives `previous_attributes.items.data[].price` as an example. It supplies no complete webhook payload or separate path for quantity. The SDK tables describe binding changes separately and mark Ruby unaffected, while the upgrade section lists Ruby v15.0.0 (changelog raw lines 11–20, 31–75, 90–97).

- [[source-stripe-subscriptions-mixed-interval#July 2025 Basil mixed interval subscriptions]] — 2025-07-30.basil reference. Dated mixed-interval subscription support and item-level periods.

## Payment defaults and related objects

A Subscription's `default_payment_method` takes precedence over `default_source`. Each must belong to the associated Customer, and a default Source must be chargeable. If neither is set, invoices use the Customer's applicable `invoice_settings.default_payment_method` or `default_source`. The response also distinguishes Customer from customer Account ownership (raw lines 197–213).

`latest_invoice` is the most recently generated invoice. `pending_setup_intent` can collect authentication for setup without immediate payment or for a payment-method change. The object describes `pending_update` as applying once `latest_invoice` is paid. See the [[source-stripe-subscriptions-pending-updates|separate November Pending Updates guide]] for its paused-resumption exception (Object raw lines 232–233 and 259–263, Pending Updates guide raw line 28).

- [[raw/stripe-changelog-acacia-2024-09-30-adds-girocard-paymentmethod-brand-network-2026-11-07]] — Acacia archived Girocard `card.network` option on specific operations and object responses.

- [[source-stripe-api-invoices-object#December 2024 Acacia automatic tax disabled reason]] — 2024-12-18.acacia reference. Invoice, Subscription and Subscription Schedule automatic-tax disabled_reason fields.

- [[source-stripe-upi-autopay#July 2025 preview UPI mandates on Invoices and Subscriptions]] — 2025-07-30.preview reference. Preview UPI mandate options and readback on Invoices and Subscriptions.

- [[source-stripe-blik#April 2026 preview BLIK recurring Billing payments]] — 2026-04-22.preview reference. Dated BLIK recurring support and exact Checkout, Subscription and Invoice settings.

- [[source-stripe-subscriptions-pending-updates#May 2026 Dahlia pending subscription update metadata]] — 2026-05-27.dahlia reference. Dated pending update metadata and separate application boundary.

- [[source-stripe-subscriptions-pending-updates#May 2026 Dahlia pending subscription update discounts]] — 2026-05-27.dahlia reference. Dated pending discount fields and readback scope.

- [[source-stripe-subscriptions-invoices#June 2026 Dahlia subscription invoice descriptions, footers and custom fields]] — 2026-06-24.dahlia reference. Dated Subscription settings for invoice presentation.

- [[source-stripe-alipay#July 2026 Dahlia Alipay send_invoice support]] — 2026-07-29.dahlia reference. Dated Alipay payment method settings for send_invoice collection.

- [[source-stripe-subscriptions-pending-updates#September 2026 Endive scheduled subscription cancellation]] — 2026-09-30.endive reference. Dated scheduled cancellation and pending update boundaries.

## Status and collection

For automatic collection, the object says an initial payment failure moves the Subscription to `incomplete`, during which only `metadata` and `default_source` can be updated. Paying the first invoice moves it to `active`. Nonpayment within 23 hours makes it terminally `incomplete_expired`, voids the open invoice and stops further invoice generation. For later required payments, failure or pending customer action can lead to `past_due`, then `canceled` or `unpaid` after retry exhaustion, depending on settings (raw lines 274–283).

`send_invoice` can show `active` with an unpaid invoice. It becomes `past_due` at missed due date and may enter `canceled` or `unpaid` after the additional deadline. The object says that in `unpaid`, subsequent invoices are created and automatically closed without payment attempts (raw lines 185–189 and 283–285).

A true `paused` Subscription stops advancing billing periods and generating invoices until resumption. `pause_collection` keeps invoice generation and the Subscription's status. `status_details` describes when and why status changed. The test-mode fixture's `active` status and latest invoice ID alone do not establish payment (raw lines 111–128, 250–251 and 274–297).

- [[raw/stripe-changelog-2015-01-26-subscriptions-report-api-invoice-failures-2026-11-07]] — January 2015 archived Subscription change to `canceled_at` for the API call or invoice-payment failure that canceled it. The `ended_at` field still recorded the actual stop.

- [[raw/stripe-changelog-2018-02-05-subscriptions-delay-first-full-invoice-future-date-2026-11-07]] — 2018-02-05 archived Stripe API reference. First full subscription invoice and future billing anchor.

- [[raw/stripe-changelog-2018-02-28-updating-canceled-subscription-no-longer-resets-status-2026-11-07]] — February 2018 archived update of a Subscription scheduled to cancel. The legacy clear action is `cancel_at_period_end=false`.

- [[raw/stripe-changelog-2018-08-23-subscription-ending-period-cannot-configured-canceling-2026-11-07]] — 2018-08-23 archived Stripe API reference. Subscription cancel operation and period-end controls.

- [[raw/stripe-changelog-2019-03-14-subscriptions-successfully-created-first-payment-fails-2026-11-07]] — 2019-03-14 archived Stripe API reference. Subscription creation on initial payment failure.

- [[raw/stripe-changelog-2019-10-17-renames-billing-attribute-2026-11-07]] — 2019-10-17 archived Stripe API reference. Subscription collection-method field history.

- [[raw/stripe-changelog-2019-10-17-replaces-subscription-start-field-2026-11-07]] — October 2019 archived `start_date` for the original Subscription start, beside the old `start` for the current Plan configuration.

### March 2026 Dahlia test subscription retention cancellation reason

The March 25, 2026 Dahlia changelog adds `canceled_by_retention_policy` to the returned `Subscription.cancellation_details.reason` enum. For automatic cancellation under Stripe’s test data retention policy, the new value replaces `cancellation_requested`. This reason applies only to subscriptions created in test mode or a sandbox, with `livemode=false`. Stripe flags a breaking change for parsers that expect the old mapping or enumerate all reason values (changelog raw lines 9–29).

The direct REST upgrade specifies `Stripe-Version: 2026-03-25.dahlia`. The note leaves the retention timetable, historical backfill and webhook payload unspecified. See [[stripe-subscriptions#Cancellation|Subscription cancellation]] for the separate lifecycle routes (changelog raw lines 69–76).

## Related Pages

- [[source-stripe-subscriptions-overview]] — Lifecycle and invoice payment outcomes.
- [[source-stripe-subscriptions-cancel]] — Direct cancellation and pending invoice items.
- [[source-stripe-subscriptions-pause#Three pause-like behaviors compared]] — Pause states and collection behavior.
- [[source-stripe-api-subscription-items-object]] — Item-level billing periods and price.

## Raw Sources

- [[raw/stripe-api-subscriptions-object-2026-12-29|December 29, 2026 · The Subscription object]]

- [[raw/stripe-changelog-dahlia-2026-03-25-adds-new-cancellation-reason-subscription-test-retention-policy-2026-11-07|March 25, 2026 Dahlia test subscription retention cancellation reason changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-deprecate-subscription-current-period-start-and-end-2026-11-07|March 31, 2025 Basil subscription item periods changelog]]
- [[raw/stripe-api-subscriptions-object-2026-11-07|Subscription object API, captured 2026-11-07]]
