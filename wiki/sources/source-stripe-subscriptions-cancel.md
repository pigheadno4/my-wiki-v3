---
title: "Stripe Subscriptions — Cancel Subscriptions"
type: source
date_ingested: 2026-11-08
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/cancel"
raw_files:
  - "stripe-billing-subscriptions-cancel-2026-12-29.md"
  - "stripe-changelog-basil-2025-07-30-cancel-at-enums-2026-11-07.md"
  - "stripe-changelog-basil-2025-05-28-cancel-at-enums-2026-11-07.md"
  - "stripe-api-subscriptions-cancel-2026-11-07.md"
  - "stripe-billing-subscriptions-cancel-2026-11-07.md"
  - "stripe-subscriptions-cancel-2026.md"
tags: [stripe, billing, subscriptions, cancellation, prorations, webhooks]
---

## December 29, 2026 · Cancel subscriptions

To cancel multiple live subscriptions, collect their IDs and cancel each through the API. For configured dispute cancellation, check the dispute amount against the original card payment even when the customer disputes the full payment.

- Get subscription IDs through Dashboard Export or the list subscriptions endpoint. The Dashboard bulk cancellation reference covers test subscriptions in a sandbox.
- Adaptive Pricing currency conversion can bring the dispute amount below the original payment amount. If automatic cancellation fails in that case, cancel manually. Test clocks are unsupported.

On 2026-11-07, the guide showed a single subscription DELETE and described eligible card disputes as being for the full amount (lines 32–43, 74–80). On 2026-12-29, it adds per-ID API instructions for multiple live subscriptions and specifies a dispute amount at least equal to the original payment, with an Adaptive Pricing exception and manual fallback (lines 32–48, 83–91). Both captures retain immediate cancellation without proration or cancellation at period end for configured disputes (2026-11-07 lines 82–88, 2026-12-29 lines 93–99).

Evidence — [[raw/stripe-billing-subscriptions-cancel-2026-12-29|Cancel subscriptions, December 29]] · Lines 41–48, Cancel multiple subscriptions. Lines 83–99, Configure automatic cancellation after a dispute.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

Stripe's [[stripe-subscriptions-cancel]] guide covers manual immediate and period-end cancellation, custom cancel dates, subscription schedules, and configured dispute-triggered cancellation. It also explains prorations, pending invoice items, invoices, events and billing-cycle anchors. The 2026-11-07 capture clarifies when custom-date prorations can be disabled and adds an optional Workflows template for pending invoice items; the 2026-05-13 capture remains historical evidence. See [[stripe]] and [[stripe-subscriptions]].

## Cancellation paths

- By default, an API or Dashboard cancellation takes effect immediately and stops future invoices for that subscription. Once canceled, the subscription can be updated only for `metadata` and `cancellation_details`; it cannot be reactivated. The May capture's Node.js `stripe.subscriptions.cancel` snippet and November curl DELETE example are dated renderings of this path.
- Setting `cancel_at_period_end=true` keeps the subscription through its already paid period. Setting it back to `false` can stop the pending cancellation before that period ends. A subscription schedule with `end_behavior=cancel` manages `cancel_at` at its final phase; adding a phase to that final phase removes the cancel date and can affect period end and anchor. The older Node.js and newer curl update examples are locators, not evidence of execution.
- The Dashboard can be configured to cancel after a dispute, but only for full-amount credit or debit card disputes. Test clocks are excluded; changes take approximately one hour. A scheduled subscription is released from its schedule before cancellation, so later schedule phases do not apply. This does not show any merchant enabled the setting.
- The guide also describes automatic cancellation after up to eight failed billing attempts, with the attempt count configurable in Dashboard settings. Pausing payment collection is distinct from canceling and does not itself change subscription status.

- [[source-stripe-subscriptions-schedules#November 2026 Subscription Schedule Cancel API]] — Separate Schedule Cancel controls for a subscription attached to an active schedule.

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-migrate-existing-customers#Validate in parallel or switch at period end]] — Dated customer migration sequence and Stripe subscription cutover timing.

- [[raw/stripe-changelog-2018-02-28-updating-canceled-subscription-no-longer-resets-status-2026-11-07]] — February 2018 archived update of a Subscription scheduled to cancel. The legacy clear action is `cancel_at_period_end=false`.

## Custom cancel date and prorations

A future `cancel_at` can shorten `items.current_period_end`, which creates prorations unless the update disables them where allowed. The guide says a custom cancel date does not offer a refund. Its November text permits prevention of the credit proration only when `cancel_at` is within the **current billing period**; being within that period alone does not suppress it. The May capture explicitly names `proration_behavior=none` as the within-period suppression path. For a cancel date outside the current period, November says prorations cannot be disabled. When `cancel_at` shortens the current period, disabling prorations can affect invoice lines differently by billing mode; this capture does not define the complete per-mode effects.

> [!warning] Contradiction
> The May 2026 capture says a credit proration is “always generated” for a custom cancellation date and, in the same passage, gives a `proration_behavior=none` prevention path within the current period. The prior source repeated the absolute claim. The November 2026 wording resolves the overstatement with the within-period condition and the outside-current-period prohibition. Do not treat all custom dates as automatically credited or all within-period dates as automatically suppressed.

For `billing_mode` subscriptions, `min_period_end` and `max_period_end` helpers resolve the earliest or latest item period-end timestamp immediately. A date more than one period away leaves the current cycle unaffected until renewal into the period containing the date. For flexible billing subscriptions in `trialing` status, changing `cancel_at` does not alter `trial_end`. The post-June-2024 billing-cycle-anchor reset guarantee is limited to subscriptions created after June 2024; older ones can retain legacy behavior.

### May 2025 preview flexible billing cancel date enums

In `2025-05-28.preview`, Stripe added `min_period_end` and `max_period_end` to `cancel_at` for subscriptions with `billing_mode=flexible`. They use the earliest and latest `items.data.current_period_end`, respectively, across all current subscription items. Each helper resolves to a timestamp immediately and later changes to item period ends leave that timestamp unchanged. (May raw lines 9–18.)

The release deprecated `cancel_at_period_end` in this preview and explicitly retained its behavior, including cancellation at the earliest end for mixed-interval subscriptions. It directed existing integrations to `cancel_at=min_period_end` and says the Subscription’s `cancel_at_period_end` field is incompatible with the new helpers. See [[source-stripe-subscriptions-mixed-interval#Key mechanics from the 2026-05-13 guide|Mixed interval subscriptions]] for later guide context. (May raw lines 20–30.)

The REST row retained the DateTime input and added the two enum values to Subscription Create and Update `cancel_at` and Invoice Create Preview `subscription_details.cancel_at`. The upgrade header was `Stripe-Version: 2025-05-28.preview`. (May raw lines 34–38 and 80–89.)

### July 2025 Basil flexible billing cancellation enums

The July Basil changelog adds `min_period_end` and `max_period_end` to `cancel_at` for mixed-interval flexible billing. They select the earliest and latest `items.data.current_period_end` across subscription items. If the same request changes an item period end, the helper uses the updated value and can reset an existing cancellation timestamp. The helpers resolve immediately and subsequent item-period changes leave the timestamp fixed. The existing `cancel_at_period_end` resolves to the earliest item end for mixed intervals. It is incompatible with these helpers. An explicit integer `cancel_at` remains an alternative. (Changelog raw lines 9–33.)

The REST table adds the enum alternatives to Subscription Create and Update `cancel_at` and [[source-stripe-api-invoices-create-preview#Next invoice or recurring estimate|Invoice Create Preview]] `subscription_details.cancel_at`, retaining the timestamp input. The direct header is `Stripe-Version: 2025-07-30.basil`. The change gives no error payload or sample cancellation outcome. The Impact note says typed Java support starts at `30.0.0` and .NET at `49.0.0`, and points to undocumented parameters until then. The generic SDK upgrade blocks name lower package versions and PHP has no binding change in this release table. (Changelog raw lines 35–59, 61–94, 131–138 and 164–171.)

## Invoice items and existing invoices

Pending invoice items can still be billed if cancellation includes a final invoice or the customer has another active subscription. The guide's manual route deletes the pending items to avoid that billing. The November capture adds an optional **Workflows** template that runs **when the subscription ends** and deletes **only its pending invoice items**. The template's presence does not establish that it was installed or run, that earlier items were retroactively deleted, or that existing invoices were erased. Metered usage can bill at period end unless `clear_usage` is used on an update; `invoice_now` can create a final invoice.

For period-end cancellation, pending prorations remain to be collected at period end. For an early cancellation, invoice items remain unprocessed unless specifically invoiced. Cancellation sets `auto_advance=false` on open and draft invoices for that subscription, pausing automatic collection and reminder emails; manual collection and emails remain possible. This does not void those invoices or discharge amounts owed.

### November 2026 Immediate Subscription Cancel API

The [November 7 Cancel reference](https://docs.stripe.com/api/subscriptions/cancel) documents `DELETE /v1/subscriptions/{id}` with a required Subscription ID. It cancels immediately and returns a Subscription with `status=canceled`. After cancellation, `metadata` and `cancellation_details` remain editable (Cancel API raw lines 5–7, 30–34 and 190–206).

`invoice_now=true` generates a final invoice for un-invoiced metered usage and new or pending proration invoice items. `prorate=true` creates a credit proration for unused time through period end. Both default to `false`. With immediate cancellation, setting both flags to `false` removes pending prorations. Period-end cancellation leaves pending prorations to be collected at the period end. Other pending invoice items can appear on a final invoice or remain pending for another Customer invoice unless manually deleted (Cancel API raw lines 9 and 198–202).

> [!warning] Automatic invoice collection scope
> The Cancel API says Stripe stops automatic collection of “all finalized invoices for the customer” by default, and automatic collection can be resumed manually (Cancel API raw line 11). The [[raw/stripe-billing-subscriptions-cancel-2026-11-07|November Billing cancellation guide]] says `auto_advance=false` for all `open` and `draft` invoices “for that subscription”, pausing collection and reminder emails. Manual collection and emails remain possible (Billing guide raw line 103). The captures leave the relationship between these invoice scopes unresolved.

The `2026-10-28.endive` request shows immediate cancellation with a non-live `canceled` response. The prerequisite Price lists `unit_amount=2000` and the response's Price shows `unit_amount=1099`. The fixture does not establish final invoice generation, collection or discharge of amounts owed (Cancel API raw lines 23–34, 104–128 and 139–176).

## Cancellation events and historical qualifications

`customer.subscription.updated` includes scheduling `cancel_at_period_end=true`; `customer.subscription.deleted` marks actual cancellation by direct delete or when the scheduled period end arrives. The update event is not the deletion event or evidence of a paid final invoice.

The warning about update parameters before API version 2018-02-28 remains in both captures: historically, any parameter on Update Subscription stopped a pending cancellation. The anchor-reset qualification above applies only to subscriptions created after June 2024.

- [[raw/stripe-changelog-2018-08-23-subscription-ending-period-cannot-configured-canceling-2026-11-07]] — 2018-08-23 archived Stripe API reference. Subscription cancel operation and period-end controls.

## Detail locators

- November: manual and period-end cancellation (raw lines 17–64); schedule and full-amount card dispute limits (66–88); invoice items and Workflows (90–107); events and stopping a pending cancel (109–139); custom date, proration and billing-mode/anchor qualifications (141–176).
- May: Node.js cancel/update examples (raw lines 35–41, 60–68, 135–159); internally mixed custom-date statement and suppression path (20); invoice and event boundaries (96–118); 2018-02-28 and post-June-2024 qualifications (145, 182).
- The November page uses curl examples where May used Node.js. Neither captured example proves an executed cancellation, refund, final invoice payment or workflow run.

## Related

- [[stripe-subscriptions-cancel]] — cancellation concept
- [[stripe-subscriptions-prorations]] — proration behavior
- [[stripe-subscriptions]] — subscription lifecycle
- [[stripe]] — company

## Raw Sources

- [[raw/stripe-billing-subscriptions-cancel-2026-12-29|December 29, 2026 · Cancel subscriptions]]

- [[raw/stripe-changelog-basil-2025-07-30-cancel-at-enums-2026-11-07|July 30, 2025 Basil flexible billing cancellation enums changelog]]
- [[raw/stripe-changelog-basil-2025-05-28-cancel-at-enums-2026-11-07|May 28, 2025 flexible billing cancellation preview changelog]]
- [[raw/stripe-api-subscriptions-cancel-2026-11-07|Cancel a Subscription API, captured 2026-11-07]]
- [[raw/stripe-billing-subscriptions-cancel-2026-11-07|Cancellation guide — captured 2026-11-07]]
- [[raw/stripe-subscriptions-cancel-2026|Cancellation guide — captured 2026-05-13]]
