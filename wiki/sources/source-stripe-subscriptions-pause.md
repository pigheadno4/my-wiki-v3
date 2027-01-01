---
title: "Stripe Subscriptions — Pause Subscriptions"
type: source
date_ingested: 2026-11-08
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/pause"
raw_files:
  - "stripe-billing-subscriptions-pause-2026-12-29.md"
  - "stripe-customer-management-pause-subscriptions-2026-11-07.md"
  - "stripe-api-subscriptions-pause-2026-11-07.md"
  - "stripe-api-subscriptions-resume-2026-11-07.md"
  - "stripe-billing-subscriptions-pause-2026-11-07.md"
  - "stripe-subscriptions-pause-2026.md"
tags: [stripe, billing, subscriptions, pause, flexible-billing, webhooks]
---

## December 29, 2026 · Pause subscriptions

Pausing a subscription immediately through the API or Dashboard suspends service and new invoice generation. Stripe moves `current_period_end` and any cancellation scheduled with `cancel_at_period_end` to the pause time, while existing invoices continue to advance.

- Direct pause requires flexible billing and automatic collection. Check the trial, status and schedule restrictions before pausing. Use payment collection pause if the customer should retain access.
- Choose how to credit unused licensed time and bill outstanding metered usage. On resume, check `status` and `pending_update` before restoring access because an HTTP `200` can leave the subscription paused.

The November 7, 2026 guide moved `current_period_end` to the pause time without addressing scheduled cancellation (lines 52–57). The December 29, 2026 guide explicitly says cancellation scheduled with `cancel_at_period_end` moves there too (lines 52–58). The two `bill_for` links dropped `api-version=2026-07-29.preview`, and request examples switched from a sample ID to a subscription ID placeholder (November 7 and December 29, lines 40–49). These edits establish no change in API availability or billing defaults.

Evidence — [[raw/stripe-billing-subscriptions-pause-2026-12-29|Pause subscriptions, December 29]] · After you pause a subscription, lines 52–58. Resume a subscription, lines 141–189. Subscriptions you can’t pause, lines 308–322.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The November 7 Stripe guide describes true subscription pause: `POST /v1/subscriptions/:id/pause` suspends service delivery and new invoice generation without canceling the subscription. Existing invoices continue to advance. This differs from `pause_collection`, which leaves access and invoice generation running, and from Stripe's automatic trial-end pause when no payment method is on file.

## Three pause-like behaviors compared

| Behavior | Invoices generated? | Service delivery? | Trigger |
|---|---|---|---|
| **True pause** (this page) | No new invoices during pause | Halted | Immediate API or Dashboard pause; configurable customer-portal self-pause; flexible billing required. A linked schedule guide covers future pause and resume attempts. |
| Pause payment collection | Yes (collection paused) | Continues | Separate payment-collection setting |
| Trial-end pause without payment method | No | Halted | System-triggered at trial end; not the Pause subscription endpoint |

> [!warning] Contradiction
> The May 13 capture said the portal only displayed paused status and subscribers could not self-pause, and described manual API resumption. The November 7 same-URL guide explicitly permits configured customer-portal self-pause and points to scheduled pause and resume attempts. The linked portal and schedule guides were not reviewed here, so their detailed eligibility, configuration, and outcome are not established by this page.

The callout above records the scope of the earlier May and November True Pause comparison. See [[source-stripe-subscriptions-pause#November 2026 Customer Portal subscription self-pause|the separately reviewed November 7 Portal guide and its configuration and eligibility details]].

- [[raw/stripe-changelog-dahlia-2026-05-27-pause-subscriptions-2026-11-07]] — 2026-05-27.preview reference. Dated subscription Pause and Resume preview.

### November 2026 Customer Portal subscription self-pause

The separate November 7 Customer Portal self-pause capture documents the Portal-specific flow. See the [[stripe-subscriptions-pause#Pause API|Pause API concept]] for the related subscription API. The May 13 display-only description and the earlier comparison above remain dated. The November Portal guide says customers can self-pause only in the redesigned portal. When the pause takes effect, status becomes `paused`, new invoices and billing-period advancement stop, and the integration controls service access. Previously created invoices remain open to collection. [Portal pause scope](../../raw/stripe-customer-management-pause-subscriptions-2026-11-07.md#L9-L13) · [Existing invoices](../../raw/stripe-customer-management-pause-subscriptions-2026-11-07.md#L81-L83)

- **Eligibility.** Require flexible billing mode, `charge_automatically`, `active` or `past_due`, no active trial offer, no scheduled cancellation and no attached subscription schedule, including one created for a portal downgrade. Live mode allows a pause only once every 12 months per subscription. Sandbox permits repeated pauses. [Eligibility](../../raw/stripe-customer-management-pause-subscriptions-2026-11-07.md#L15-L28) · [Sandbox recurrence](../../raw/stripe-customer-management-pause-subscriptions-2026-11-07.md#L102-L112)
- **Configuration.** Enable pause and choose durations in Dashboard or on Portal Configuration Create or Update. Set `features.subscription_pause.enabled=true` and `features.subscription_pause.duration.interval_options`. The default is one month. Up to five unique durations are allowed, each at most three years. See [[source-stripe-api-customer-portal-configurations-create#Overview]]. [Configuration, default and fixture](../../raw/stripe-customer-management-pause-subscriptions-2026-11-07.md#L30-L59)
- **Scheduling and resume.** The portal creates a Subscription Schedule with a pause at the end of the current billing period. Before then, the customer can remove the upcoming pause. During pause, customers can resume early or cancel and cannot change plans. The guide specifies `resume_at.type=duration`, `billing_cycle_anchor=resume_at`, `payment_behavior=resume_on_payment_success`, and `proration_behavior=create_prorations`. A pending required resumption payment leaves the subscription paused after the planned date until payment succeeds. Check actual status. See the separate [[source-stripe-billing-subscriptions-pause-schedules]] guide for general scheduling. [Portal sequence and settings](../../raw/stripe-customer-management-pause-subscriptions-2026-11-07.md#L62-L83)

For access, verify webhook signatures and wait for the actual `customer.subscription.paused` event before suspending service. Restore it on `customer.subscription.resumed`. The guide also lists `customer.subscription.updated` on both transitions. The scheduling event table says the subscription stays active until the pause date. Separately, the guide lists `past_due` as eligible and says the subscription retains its current status before the pause. The schedule-created event marks the planned pause; `subscription_schedule.updated` or `subscription_schedule.released` covers removing a scheduled pause or resuming early. A Portal Session with flow type `subscription_pause` deep-links to the pause flow. The test-clock steps are a sandbox procedure. [Status before pause](../../raw/stripe-customer-management-pause-subscriptions-2026-11-07.md#L62-L68) · [Events and deep link](../../raw/stripe-customer-management-pause-subscriptions-2026-11-07.md#L85-L100) · [Sandbox procedure](../../raw/stripe-customer-management-pause-subscriptions-2026-11-07.md#L102-L112)

## Requirements and limitations

- The pause endpoint requires flexible billing mode; resume requires `collection_method=charge_automatically`. Pause is unavailable for `send_invoice` and classic billing mode.
- November's limitation table excludes active **subscription-level** free trials configured with `trial_end` or `trial_period_days`, but expressly exempts item-level trial offers.
- A subscription cannot be paused when status is `unpaid`, `paused`, `incomplete`, `incomplete_expired`, or `canceled`.
- An attached subscription schedule blocks direct pause; the November guide says to add a pause schedule or release the schedule first. An active billing schedule also blocks pause until cleared. See [[source-stripe-billing-revenue-recovery-smart-retries-pause-on-payment-failure#Invoice and schedule effects]] for the separate account-level Revenue Recovery route. If automatic pause takes effect for an eligible subscription with an attached schedule, the captured guide says Stripe replaces the schedule’s pause entries while retaining its phases.
- The May capture additionally listed an attached cadence and said a schedule or cadence could not be attached to a paused subscription. November omits those statements; this is not evidence of their removal or reversal. See both raw captures for the dated wording.

- [[source-stripe-billing-subscriptions-pause-schedules#Dates and resume defaults]] — November schedule route for an already-paused subscription with no attached schedule, using `from_subscription`.

- A coupon keeps its original validity period, which continues to run while paused.

## Pause behavior and billing

The pause takes effect immediately: status becomes `paused`, each item's `current_period_end` moves to the pause time, and new subscription invoices stop for the pause duration. Existing invoices continue advancing. Stripe sends `customer.subscription.paused`, `customer.subscription.updated`, and `entitlements.active_entitlement_summary.updated` for subscription and access handling.

`bill_for.unused_time_from` controls credit for unused licensed time: `now` (default), `item_current_period_start`, or `none`. `bill_for.outstanding_usage_through` controls metered usage: `now` (default) or `none`. `invoicing_behavior` defaults to `pending_invoice_item`; `invoice` invoices credits/debits immediately. The November response includes `status_details.paused.transitioned_at` and a reason such as `pause_requested`, `trial_end_without_payment_method`, or `system`. See new raw lines 65–113 for exact parameters and shape.

The pause invoice preview is non-mutating. It returns an invoice only when `invoicing_behavior=invoice` **and** the `bill_for` settings create billable credits or debits; otherwise Stripe returns 404. A restricted API key needs `subscription_write` to pause or resume and `invoice_read` to preview invoices.

The May API example used `Stripe-Version: preview` and `type=subscription`:

```bash
POST /v1/subscriptions/sub_xxx/pause
Stripe-Version: preview
type=subscription

bill_for[unused_time_from][type]=now
bill_for[outstanding_usage_through][type]=now
invoicing_behavior=pending_invoice_item
```

November's example omits the header and `type` parameter, while its pause API link contains `api-version=2026-07-29.preview`. The omission does not establish that May's parameters are rejected or that the endpoint is generally available.

- [[raw/stripe-changelog-dahlia-2026-06-24-preview-invoices-before-pausing-subscription-2026-11-07]] — 2026-06-24.preview reference. Dated preview invoice input for planned subscription Pause.

- [[raw/stripe-changelog-endive-2026-09-30-pause-subscription-2026-11-07]] — 2026-09-30.endive reference. Dated subscription Pause release and separate Resume and Schedule Update routes.

### November 2026 Subscription Pause API

The [November 7 Pause reference](https://docs.stripe.com/api/subscriptions/pause) documents `POST /v1/subscriptions/{id}/pause` with a required Subscription ID. It transitions the Subscription to `paused` and returns it. While paused, it generates no invoices and advances to no new billing periods. Resume is a separate operation. The direct Pause API excludes Subscriptions with attached schedules (raw lines 5–7, 24–31 and 187–212).

At pause initiation, `bill_for` controls what to bill. The default `invoicing_behavior=pending_invoice_item` creates pending items for current-period credits and debits. With `invoicing_behavior=invoice`, the Pause mutation bills current-period credits and debits immediately **if pausing creates invoice items**. It generates no invoice when there are no items. The guide's separate preview behavior above concerns a non-mutating request. `type=subscription` defaults and pauses collection, billing and servicing (raw lines 192–208).

The `2026-10-28.endive` request supplies `type=subscription`. Its non-live result shows `status=paused`, `pause_collection=null` and `schedule=null`. Its `latest_invoice` ID does not establish invoice creation at pause initiation (raw lines 24–31, 136–141 and 170–185).

## Resume behavior

The November guide provides Dashboard and API resume flows and links to a scheduled resume-attempt guide. Resume requires `charge_automatically`. If no resumption invoice is generated, status becomes `active` immediately. If one is generated, Stripe finalizes it; payment or manual uncollectible marking makes the subscription active, while voiding leaves it paused. A `200` response alone can still leave the subscription `paused` pending invoice payment: inspect `status` and `pending_update`.

| Outcome | `resume_on_payment_attempt` (default) | `resume_on_payment_success` (recommended by guide) |
|---|---|---|
| Payment during resume request | None; use Pay invoice endpoint | Attempt with default payment method or sufficient cash balance; otherwise error |
| Failed payment | `past_due`, no automatic return to paused | Remains `paused` |
| Invoice retries | None | Yes, unless retry settings disable them |
| Pending-update expiry | 23 hours after resume request | 1 year after resume request |

The May source's no-attempt, `past_due`, and 23-hour descriptions match the November **default** branch, not every resume. May's example used `Stripe-Version: preview` and `billing_cycle_anchor=unchanged`; November shows `payment_behavior=resume_on_payment_success` and `billing_cycle_anchor[type]=now`. These are dated examples, not proof that either earlier form was invalidated. The resumption invoice preview also does not mutate the subscription; see new raw lines 190–203.

- [[source-stripe-billing-subscriptions-pause-schedules]] — Billing subscriptions pause schedules.

- [[raw/stripe-changelog-dahlia-2026-05-27-pause-subscriptions-2026-11-07]] — 2026-05-27.preview reference. Dated subscription Pause and Resume preview.

- [[raw/stripe-changelog-endive-2026-09-30-pause-subscription-2026-11-07]] — 2026-09-30.endive reference. Dated subscription Pause release and separate Resume and Schedule Update routes.

### November 2026 Subscription Resume API

The [November 7 Resume reference](https://docs.stripe.com/api/subscriptions/resume) documents `POST /v1/subscriptions/{id}/resume` for a paused Subscription using `charge_automatically`. It requires the Subscription ID and returns the Subscription. Without a resumption invoice, status becomes `active` immediately. If an invoice is generated, Stripe finalizes it immediately. Payment or marking it uncollectible activates the Subscription, while manually voiding it leaves the Subscription paused (raw lines 5–16, 172–174 and 202–204).

- `resume_on_payment_attempt` is the default. Stripe does not attempt payment on the finalized resumption invoice in the request. Use [[source-stripe-api-invoices-pay|Pay an Invoice]] to attempt it manually. Success activates the Subscription and failure sets it to `past_due`. With no attempt after 23 hours, Stripe voids the invoice and the Subscription stays `paused` (raw lines 178–182).
- `resume_on_payment_success` immediately attempts payment on the finalized resumption invoice. Success activates the Subscription and failure leaves it `paused`; manual payment can follow. If unpaid one year after **invoice creation**, Stripe voids the invoice and leaves the Subscription `paused`. This API passage describes invoice voiding. The guide above separately describes `pending_update` expiry (raw lines 184–185).

`billing_cycle_anchor` defaults to `now`, which generates no proration. With `unchanged`, `proration_behavior` applies and defaults to `create_prorations`. `always_invoice` invoices prorations immediately, and `none` disables them. `proration_date` can match the calculation time used in [[source-stripe-api-invoices-create-preview|Create Preview]] (raw lines 175–176 and 187–200).

The `2026-10-28.endive` fixture sends `billing_cycle_anchor[type]=now` and shows a test-mode `active` Subscription. The fixture gives no resumption invoice payment outcome. See [[source-stripe-subscriptions-pause-payment]] for the separate collection-pause path (raw lines 11–16, 121–126 and 155–170).

## Webhooks and verification

| Event | When |
|---|---|
| `customer.subscription.paused` | Subscription pauses |
| `customer.subscription.resumed` | Subscription resumes |
| `customer.subscription.updated` | Either transition |
| `entitlements.active_entitlement_summary.updated` | Entitlements change due to pause/resume |

Verify webhook signatures before processing. The guide also supplies an illustrative mid-cycle dollar example, test-clock checks, and a Sigma query for paused status/reason. Those examples do not guarantee a particular invoice amount, eligible account, or successful payment.

## Related pages

- [[stripe-subscriptions-pause]] — concept page
- [[source-stripe-subscriptions-pause-payment]] — pause collection distinction
- [[stripe-subscriptions-cancel]] — cancellation patterns
- [[stripe-subscriptions]] — subscription concept
- [[stripe]] — company page

## Raw Sources

- [[raw/stripe-billing-subscriptions-pause-2026-12-29|December 29, 2026 · Pause subscriptions]]

- [[raw/stripe-api-subscriptions-pause-2026-11-07|Pause a Subscription API, captured 2026-11-07]]
- [[raw/stripe-api-subscriptions-resume-2026-11-07|Resume a Subscription API, captured 2026-11-07]]
- [[raw/stripe-billing-subscriptions-pause-2026-11-07|Stripe pause guide, November 7 2026]] — updated same-URL capture
- [[raw/stripe-subscriptions-pause-2026|Stripe pause guide, May 13 2026]] — historical capture
- [[raw/stripe-customer-management-pause-subscriptions-2026-11-07|November 2026 Customer Portal subscription self-pause guide]]
