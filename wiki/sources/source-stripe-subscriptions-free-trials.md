---
title: "Stripe — Free Trial Periods on Subscriptions (Legacy trial_end)"
type: source
date_ingested: 2026-11-08
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/trials/free-trials"
raw_files:
  - "stripe-billing-subscriptions-trials-free-trials-2026-12-29.md"
  - "stripe-changelog-2018-05-21-subscriptions-default-no-trial-period-plan-2026-11-07.md"
  - "stripe-billing-subscriptions-trials-free-trials-2026-11-07.md"
  - "stripe-subscriptions-free-trials-2026.md"
tags: [stripe, subscriptions, free-trials, legacy, trial-end, trial-period-days, pause, resume]
---

## December 29, 2026 · Use free trial periods on subscriptions

Create a legacy Stripe subscription trial with a future Unix timestamp in `trial_end` or an integer number of days in `trial_period_days`, up to 730 days. Stripe recommends Trial Offers for new integrations.

- A payment method is optional at signup. Consider safeguards against automated abuse and comply with card network trial requirements. If no method is available at trial end, `trial_settings.end_behavior.missing_payment_method` can cancel immediately, pause without invoicing or create an invoice. With `create_invoice`, the subscription becomes `past_due` if the method is still missing at finalization.
- Resume a `paused` subscription before extending its trial. The API can start resumption without a payment method, but reactivation requires payment of the resumption invoice. It automatically voids after 23 hours if its PaymentIntent has no attached payment method and remains unconfirmed.

On November 7, 2026, Stripe described `trial_end` as a timestamp and listed Accounts v2 as generally available for Connect users (lines 15, 39, 45). On December 29, 2026, Stripe explicitly instructed readers to replace the creation example with a future Unix timestamp and included Global Payouts alongside Connect. Other Stripe users remained in public preview, with a preview version required for participants (lines 15, 39). Both captures retain the 730-day limit and allow `trial_end=now` on update to end a trial immediately (lines 45–56).

Evidence — [[raw/stripe-billing-subscriptions-trials-free-trials-2026-12-29|Use free trial periods on subscriptions, December 29]] · December 29, 2026, lines 7–56, 85–92, 250, 277–301

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Both the May 12 and November 7, 2026 captures call `trial_end` free-trial periods a **legacy** integration path and recommend Trial Offers for new integrations. The November page adds a comparison link. Trial Offers are a separate preview path with their own constraints; the legacy Checkout trial example remains documented here.

## Trial period and first invoice

- Supply `trial_end` as a timestamp, or `trial_period_days` as an integer. The trial period cannot exceed 730 days. `trial_end=now` can end a trial early.
- Accounts v2 customer-configured Account examples use `customer_account`; Customers v1 examples use `customer`. The November capture says Accounts v2 was generally available for Connect users and in public preview for other Stripe users, with a preview version required for participants.
- A trial may start without a payment method. Stripe still creates an immediate zero-amount invoice whose line description includes “Free trial.”
- When the trial ends and the subscription is not `paused`, Stripe creates an invoice and emits `invoice.created`, then attempts to charge about an hour later. These steps do not establish that payment succeeds or that a specific subscription becomes active.
- Usage recorded during a trial is not billed then, but can be viewed in the meter event summary. For a `paused` subscription, meter events may be sent but are not invoiced; future invoices include only events after resume. Legacy usage records cannot be created while paused.

- [[source-stripe-api-plans-update]] — Legacy trial_from_plan behavior and the separate explicit subscription trial inputs.

- [[source-stripe-subscriptions-trial-offers#November 2026 trial-offer comparison]] — Dated comparison of item-level Trial Offers and subscription-level free trials.

- [[raw/stripe-changelog-2018-05-21-changing-subscription-new-plan-extends-trial-2026-11-07]] — May 2018 archived plan switch with explicit `trial_from_plan=true` grants the new Plan’s full trial period without subtracting time already served.

- [[raw/stripe-changelog-2018-07-27-ending-subscription-trial-uses-request-timestamp-2026-11-07]] — 2018-07-27 archived Stripe API reference. Immediate trial termination timestamp.

### May 2018 trial_from_plan default and exception

The [May 21, 2018 changelog note](https://docs.stripe.com/changelog/2018-05-21/subscriptions-default-no-trial-period-plan), captured November 7, 2026, says creating or updating a Subscription began to default `trial_from_plan` to `false`. That stopped automatic inheritance of a Plan's `trial_period_days`. The note gives `trial_from_plan=true` as the explicit opt-in and recommends configuring the trial on the Subscription itself (raw lines 9–13).

An already-trialing Subscription keeps its trial when switching to a new Plan with `trial_from_plan` omitted. This exception belongs to the historical Plan-switch behavior. The REST upgrade example pins `Stripe-Version: 2018-05-21` (raw line 21). See [[source-stripe-api-plans-update#Legacy Plan update fields|Plan Update fields]] for the separate Plan-side lookup, [[source-stripe-subscriptions-trial-offers#November 2026 trial-offer comparison|Trial Offers comparison]] for item-level trials, and [[source-stripe-api-changelog#2018|Stripe API Changelog for 2018]] for the release archive.

## No-payment-method end behavior

Set `trial_settings.end_behavior.missing_payment_method` on the subscription:

| Value | Documented result at trial end without a payment method |
|---|---|
| `cancel` | The subscription cancels. A later paid service requires a new subscription. |
| `pause` | The subscription enters `paused`, stops cycling and invoicing, and can remain paused indefinitely until resumed. |
| `create_invoice` | Stripe invoices; if there is still no method when the invoice finalizes, the subscription moves to `past_due`. |

A truly `paused` subscription stops generating invoices. `pause_collection` instead stops collection while invoicing and billing periods continue.

For a no-method **Checkout Session**, the examples set `subscription_data.trial_settings.end_behavior.missing_payment_method` to `cancel` or `pause` and `payment_method_collection=if_required`, making payment-information collection optional in that Checkout Session. That Checkout setting is not a global rule for all subscription flows. The API create examples also include `payment_settings.save_default_payment_method=on_subscription`; the guide does not say that setting is required for the missing-method behavior.

- [[source-stripe-subscriptions-trial-offers#Trial state, renewal and payment method]] — Separate dated item-level Trial Offers requirements and payment-method scope.

## Dashboard controls (November 2026)

The November Dashboard guide offers **Pause or cancel if free trial ends without a payment method**. For cancel, select **Cancel immediately** and expect `customer.subscription.deleted`. For pause, select **Pause** and expect `customer.subscription.paused`. The option is hidden if a payment method was provided or **Email invoice to customer with link to payment page** was selected. This visibility statement describes this Dashboard flow, not every API configuration.

The May pause instructions inconsistently said to select **Cancel subscription** while expecting `customer.subscription.paused`. Use the November **Pause** instruction for the newer captured UI.

## Resume a paused subscription

Use the Dashboard, API `resume` endpoint, customer portal, or hosted invoice page to resume. Adding a payment method alone is not the documented reactivation gate. The API can start resume without a method attached, for example to view the invoice, but **the resumption invoice must be paid before the subscription is reactivated**. The guide says the invoice automatically voids after 23 hours **if its associated PaymentIntent has no payment method attached and is unconfirmed**. This is a conditional void rule, not an unconditional 23-hour payment deadline.

The endpoint can optionally change `billing_cycle_anchor` or create prorations. With `billing_cycle_anchor=unchanged`, a debit proration may cover the partial period unless `proration_behavior=none`; `always_invoice` also creates a current-period invoice. With `billing_cycle_anchor=now`, the new cycle starts now. The guide does **not** specify the default anchor value on resume. November Dashboard controls explicitly offer **Reset billing cycle anchor to now** and an optional prorated bill.

The customer portal example lets a customer select **Start subscription** and add a method; the hosted invoice page offers **Authorize and pay**. Both are payment/resumption actions, not evidence that attachment alone reactivates the subscription.

## Other trial behavior and version scope

For most subscriptions given a later trial, `trial_start` continues to show the first trial's start. As of API version `2025-04-30`, a subscription using `billing_mode=flexible` instead reports the most recent trial's start. Adding items during a trial can create zero-amount invoices; a one-time price added through `add_invoice_items` can still be charged during the trial. The guide also illustrates a free trial followed by a prorated period before a fixed billing-cycle anchor. Its fixed historical timestamps are examples, not valid current request values.

The May capture used Node examples and the November capture uses curl for corresponding operations. That presentation change does not establish removal of the Node SDK path.

- [[raw/stripe-changelog-2014-01-31-trial-end-dates-canceled-subscriptions-2026-11-07]] — 2014-01-31 historical Stripe API change. Trial end dates are no longer computed for canceled subscriptions.

## Related Pages

- [[stripe-subscriptions]] — subscription concepts and Checkout trial use
- [[stripe-subscriptions-trial-offers]] — separate Trial Offers preview path
- [[stripe]] — company page

- [[source-stripe-subscriptions-trial-compliance#November 2026 trial compliance guidance]] — Billing subscriptions trials manage trial compliance.

## Raw Sources

- [[raw/stripe-billing-subscriptions-trials-free-trials-2026-12-29|December 29, 2026 · Use free trial periods on subscriptions]]

- [[raw/stripe-changelog-2018-05-21-subscriptions-default-no-trial-period-plan-2026-11-07|May 21, 2018 Subscription Plan trial default change, captured November 7, 2026]]
- [[stripe-billing-subscriptions-trials-free-trials-2026-11-07]] — November 7, 2026 Stripe guide
- [[stripe-subscriptions-free-trials-2026]] — May 12, 2026 Stripe guide
