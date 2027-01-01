---
title: "Stripe — Pause and Resume Subscriptions on a Schedule"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/pause/schedules"
raw_files:
  - "stripe-billing-subscriptions-pause-schedules-2026-11-07.md"
tags: [stripe, billing, subscriptions, subscription-schedules, endive]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide uses `pause_schedules` on a Subscription Schedule to pause a subscription and optionally schedule the start of a resume attempt. It requires flexible billing and `charge_automatically` on the subscription and every phase. An existing schedule can be updated, or a schedule created with `from_subscription` can include the pause schedule in that request. Each schedule supports one pause entry. Restricted keys need `subscription_write` and preview also needs `invoice_read`. The shown API requests use `2026-09-30.endive` (raw lines 9–20 and 43–69).

## Dates and resume defaults

- Schedule a future pause with or without a later resume, pause immediately with `pause.pause_at.type=now`, or add a resume to an already paused subscription. For the last case, omit `pause` or match its original timestamp. Omit pause settings for a pause that already happened (raw lines 22–45 and 71–152).
- Dates must be within 20 years of the request and a resume must follow the pause. Future timestamps must fall strictly after the schedule start. When creating with `from_subscription`, `pause_at.type=now` can equal it. The subscription cannot be in trial at the pause or enter trial while paused. `end_behavior=cancel` requires both dates strictly before the schedule end. `release` permits actions at the end, with neither date allowed after it (raw lines 31–41).
- Scheduled resume defaults to `billing_cycle_anchor=resume_at` and `payment_behavior=resume_on_payment_success`. The direct Resume endpoint defaults to `now` and `resume_on_payment_attempt`. A resume date starts an attempt, which can succeed immediately for no invoice, no payment due or synchronous success. A paused subscription with an attached schedule can start an immediate attempt via `resume.resume_at.type=now` (raw lines 9–11, 154–173 and 280–313).

## Replace, edit, preview or remove

Providing `pause_schedules` replaces the current entry. Use the existing `key` to retain omitted parameters. A missing or unknown key creates a replacement and discards prior settings and status. Once paused, the pause time and settings are fixed. The resume can be edited while `scheduled` or `error`; `pending` and `requires_action` block edit, removal and replacement until the resumption invoice is resolved. `succeeded` blocks editing or removing that resume while allowing the pause schedule to be cleared or replaced. Before an attempt, use the key with `resume: ""` to remove only the resume, or clear the whole entry with `pause_schedules: ""`. Clearing a planned action does not reverse an applied pause or resume the subscription (raw lines 175–194 and 217–278).

Use Invoice Create Preview with `schedule` and `schedule_details.pause_schedules` to see **one next invoice** without saving the change. Expanding `parent.subscription_details.subscription` gives the projected subscription. A paused subscription without future resumption has no upcoming invoice. Include a future resume in the preview to see resumption billing. Deferred pause credits or charges can appear later (raw lines 196–215).

## Action statuses and resumption invoices

Track action statuses under `pause_schedules[0].pause.status.type` and `pause_schedules[0].resume.status.type` separately from Subscription Schedule and Subscription status. A future scheduled pause does not stop service until it takes effect. A successful pause stops new invoices while existing invoices continue to advance. Stripe sends `customer.subscription.paused` when the action takes effect and `customer.subscription.resumed` when resume succeeds. Verify webhook signatures and check the current Subscription and resume status before restoring service (raw lines 166–173 and 303–339).

| Resume status | Guide meaning |
| --- | --- |
| `scheduled` | Attempt has not started. |
| `pending` | Waiting on payment under `resume_on_payment_success`. Payment can have failed, require authentication or still be processing. |
| `requires_action` | Under `resume_on_payment_attempt`, the resumption invoice is finalized and payment has not been attempted. Initiate payment to continue. |
| `succeeded` | Subscription is `active` or `past_due`. A failed attempt under `resume_on_payment_attempt` can yield `past_due`; check invoice payment separately. |
| `error` | Attempt failed. Inspect error and current Subscription and invoice state. |

`pending` and `requires_action` leave the Subscription paused with a `pending_update`. Its `latest_invoice` is the resumption invoice, distinct from any earlier failure invoice that caused the pause. For the described `resume_on_payment_success` recovery, payment or manually marking the invoice uncollectible completes the resume. Automatic uncollectible marking after final retries leaves it paused. Voiding or expiry discards the update, leaves it paused and sets the resume status to `error` (raw lines 331–351).

A failed scheduled pause also marks its planned resume as `error`. Change both times to reschedule both actions; changing only the pause leaves the resume in error. Resending an errored timestamp preserves the error and changing only settings returns an error. Immediate validation failure saves no requested changes, while a future execution failure can be recorded as an action error (raw lines 353–359).

## Billing and phase order

At the same timestamp, pause precedes a renewal or phase transition. A successful pause prevents the next billing period and recurring charge. If the pause fails, the phase can still transition and bill. A phase transition precedes a resume attempt at the same time and the resume uses the updated subscription. Phases continue changing items and prices while paused, without phase-start recurring fees, prorations or `add_invoice_items`. The pause or resume action itself can generate invoices or items according to its settings. Existing item periods are retained, new item periods start and end at the pause time, and a phase-start billing anchor change does not advance those periods (raw lines 361–394).

The Test Clock scenarios cover these ordering and payment cases and compare a delayed or authentication-required resume against a successfully resolved attempt. They describe test instructions (raw lines 396–404).

## Related Pages

- [[stripe-subscriptions-pause]] — true pause, direct resume and payment collection boundaries.
- [[source-stripe-subscriptions-pause#Resume behavior]] — direct resume and its payment settings.
- [[source-stripe-subscriptions-schedules#Updating schedules]] — Subscription Schedule updates and phases.
- [[source-stripe-api-invoices-create-preview]] — invoice preview API.

## Raw Sources

- [[raw/stripe-billing-subscriptions-pause-schedules-2026-11-07|Stripe guide captured November 7, 2026]]
