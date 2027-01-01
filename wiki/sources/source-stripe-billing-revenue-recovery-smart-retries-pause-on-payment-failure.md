---
title: "Stripe Pause Subscriptions After Payment Failure"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/revenue-recovery/smart-retries/pause-on-payment-failure"
raw_files:
  - "stripe-billing-revenue-recovery-smart-retries-pause-on-payment-failure-2026-12-29.md"
  - "stripe-billing-revenue-recovery-smart-retries-pause-on-payment-failure-2026-11-07.md"
tags: [stripe, billing, revenue-recovery, subscriptions, pause]
---

## December 29, 2026 · Pause subscriptions after payment failure

Stripe can pause eligible flexible-mode subscriptions after the first failed renewal payment or the final failed attempt, stopping service and new subscription invoices. If you also schedule cancellation, use a fixed `cancel_at` date because `cancel_at_period_end=true` causes cancellation at pause time.

- Account-wide settings exclude pending-update invoices from both pause timings. First-failure pause excludes initial invoices, requires retries and requires a final action of cancel or pause. If Stripe cannot apply a configured pause, the subscription remains `past_due` after first failure or is canceled after final failure.
- The triggering invoice stays `open`. Stripe replaces any existing schedule `pause_schedules` with an open-ended pause. Automatic resumption requires payment or manual marking as `uncollectible` of the triggering invoice and any resulting resumption invoice. Voiding the triggering invoice requires manual resumption.

The November 7, 2026 guide ended with pause identification and gave no scheduled-cancellation guidance (lines 88–93). The December 29, 2026 guide adds a fixed `cancel_at` recommendation and warns that `cancel_at_period_end=true` cancels at pause time because pausing resets `current_period_end` (lines 95–101). Eligibility, pause timing and resumption instructions remain unchanged (both captures, lines 15–86).

Evidence — [[raw/stripe-billing-revenue-recovery-smart-retries-pause-on-payment-failure-2026-12-29|Pause subscriptions after payment failure, December 29]] · Eligibility and Configure pause timing, lines 15–39. Behavior while paused and Configure resume behavior, lines 41–86. Schedule cancellation, lines 95–101.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] [[stripe-billing-revenue-recovery|Revenue Recovery]] guide documents true Subscription pause after the first failed renewal invoice payment or the final failed attempt. Account-wide settings apply only to eligible flexible-mode subscriptions. The first-renewal action excludes initial invoices and does not apply when retries are disabled. A failed pending-update invoice is exempt from both pause timings and leaves the existing subscription active. When the configured action cannot pause the subscription, first failure leaves it `past_due` and final failure cancels it. The Dashboard requires the final action to be cancel or pause when the first-failure pause is enabled (raw lines 7–39).

- [[raw/stripe-changelog-endive-2026-09-30-pause-on-payment-failure-2026-11-07]] — 2026-09-30.endive reference. Dated pause on payment failure and separate resume outcome.

## Invoice and schedule effects

Pausing sets `status=paused`. Stripe captures outstanding metered usage through pause time as a pending invoice item. Only first-renewal-failure pause creates a credit for licensed time from each item's current period start through period end. Stripe creates no invoice at pause time or new subscription invoices while paused. The triggering invoice remains open, and further failures do not move the subscription back to `past_due`. If attached, the Subscription Schedule retains its configured phases, but Stripe replaces its existing `pause_schedules` value with an open-ended pause and adds an immediate resume entry if it resumes automatically (raw lines 41–56).

- [[raw/stripe-changelog-endive-2026-09-30-pause-on-payment-failure-2026-11-07]] — 2026-09-30.endive reference. Dated pause on payment failure and separate resume outcome.

## Resume after settling the triggering invoice

Select automatic resumption or leave the subscription paused for manual resumption. Automatic resumption starts when the original triggering invoice is paid or manually marked uncollectible. If Stripe can debit and creates a resumption invoice, settle that invoice by payment or manual uncollectibility too. It includes outstanding usage for both pause types and unused-time credit only for a first-renewal-failure pause. Choose whether to reset the billing cycle anchor on automatic resume (raw lines 58–73).

Automatic uncollectibility at final failure, payment of a different invoice or revision, and voiding the triggering invoice do not start automatic resumption. Voiding requires manual resumption. For a test clock, advance it after settling the triggering invoice to start the resume attempt. Settlement of a created resumption invoice resumes immediately, without another clock advance. Read `status_details.paused.subscription.type` for `first_payment_failure` or `final_payment_failure` (raw lines 75–93).

- [[raw/stripe-changelog-endive-2026-09-30-pause-on-payment-failure-2026-11-07]] — 2026-09-30.endive reference. Dated pause on payment failure and separate resume outcome.

## Related Pages

- [[stripe-billing-revenue-recovery]] — Recovery settings and payment outcomes.
- [[source-stripe-billing-revenue-recovery-smart-retries]] — Retry schedules and disposition.
- [[stripe-subscriptions-pause]] — True pause behavior and general eligibility.
- [[source-stripe-subscriptions-pause-payment]] — Separate payment-collection pause.

## Raw Sources

- [[raw/stripe-billing-revenue-recovery-smart-retries-pause-on-payment-failure-2026-12-29|December 29, 2026 · Pause subscriptions after payment failure]]

- [[raw/stripe-billing-revenue-recovery-smart-retries-pause-on-payment-failure-2026-11-07|Stripe guide captured November 7, 2026]]
