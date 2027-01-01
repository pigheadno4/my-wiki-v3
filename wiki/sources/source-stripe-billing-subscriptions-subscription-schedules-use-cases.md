---
title: "Stripe — Subscription schedules use cases"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-subscriptions-schedules]
canonical_url: "https://docs.stripe.com/billing/subscriptions/subscription-schedules/use-cases"
raw_files:
  - "stripe-billing-subscriptions-subscription-schedules-use-cases-2026-12-29.md"
---

## December 29, 2026 · Subscription schedules use cases

Stripe’s December 29, 2026 guide shows how businesses use the Dashboard or API to automate subscription start dates, plan changes, quantities, discounts, manual tax rates and billing cycle resets. It also covers attaching schedules to existing subscriptions, releasing or canceling them and setting up fixed-term installments.

- For the tier examples, select a customer and monthly recurring prices and replace the sample IDs and timestamps. Use `customer_account` for customer-configured Accounts v2 objects and `customer` for Customers v1. Setting phase `duration` requires Stripe API version `2025-06-30.basil` or later.
- A future `start_date` delays subscription creation until that date. Backdating creates the subscription immediately and bills elapsed time. The example’s 12-month phase must still end in the future. The application controls customer access.
- To attach a schedule through the API, pass `from_subscription` without `customer`, `start_date` or `phases`. Stripe creates one phase matching the current billing period and configuration without migration proration invoice items. Update the schedule separately to add a future tier. Resubmit all current items, settings and future phases you want to retain because Stripe unsets omitted parameters.
- In the Dashboard, choose **Forever** to continue billing under the final phase. A finite final end date cancels the subscription. For fixed-duration release with continued billing, use API `end_behavior=release`. The six-month installment example deliberately uses `end_behavior=cancel` or a Dashboard end date six monthly billing cycles after the start.
- The release and cancellation APIs take the schedule ID and accept `not_started` or `active` schedules. Release removes remaining phases and preserves an existing subscription. Immediate cancellation also cancels an active associated subscription. Before start, neither operation creates a subscription.
- To reset billing at a future transition, set `billing_cycle_anchor=phase_start` on the incoming phase. The Dashboard’s **Reset billing cycle anchor to now** takes effect when that phase starts and is hidden if the phase already starts on a billing cycle boundary.

Evidence — [[raw/stripe-billing-subscriptions-subscription-schedules-use-cases-2026-12-29|Subscription schedules use cases, December 29]] · Current lines 9–17 cover setup and final-phase behavior, 19–71 future starts and backdating, 73–91 migration, 93–222 tier changes and update safeguards, 224–318 quantities, coupons and manual tax rates, 320–346 release and cancellation, 348–382 billing cycle resets, and 384–482 installments, including the API version requirement at line 405 and Accounts v2 and Customers v1 examples at lines 407–471.

## Related

[[stripe]] · [[stripe-subscriptions-schedules]]

## Raw Sources

- [[raw/stripe-billing-subscriptions-subscription-schedules-use-cases-2026-12-29|December 29, 2026 · Subscription schedules use cases]]

