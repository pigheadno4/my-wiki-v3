---
title: "Stripe Billing Automations"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/automations"
raw_files:
  - "stripe-billing-automations-2026-11-07.md"
tags: [stripe, billing, automations, invoices, revenue-recovery]
---

## Overview

The [[stripe|Stripe]] guide captured November 7, 2026 describes [[stripe-billing-automations|Billing Automations]], no-code Dashboard workflows for subscription and invoice events. A rule combines a trigger, optional filters, and an ordered sequence of actions and delays. For each event, Stripe evaluates matching triggers by priority and runs the first automation whose filters match. An executing automation bypasses the global settings. Turning a rule off lets you choose whether to finish or immediately cancel in-progress executions (raw lines 7–25 and 78–98).

## Triggers, filters and actions

Due-date reminders apply to `send_invoice` invoices and end when paid or voided. Finalized and overdue invoice rules also end when `auto_advance` is disabled. The overdue trigger applies to send invoices. Separate triggers exist for the first failed attempt on a subscription invoice and on a standalone invoice, both ending on paid, voided or disabled `auto_advance`. Subscription cancellation is a separate trigger for actions including customer confirmation. Available filters vary by trigger and can use metadata, amount converted to the default currency, subscription interval or product. See the trigger and action tables for eligibility (raw lines 29–76).

When using Automations, the guide puts `next_payment_attempt` in `invoice.updated` rather than `invoice.payment_failed` webhooks (raw line 27). For a subscription payment failure, marking the subscription unpaid still generates draft invoices in subsequent periods. Canceling disables new subscription invoices and stops automatic collection of its existing invoices by setting `auto_advance=false` (raw lines 66–69).

> [!warning] Contradiction
> The action table says Cancel subscription immediately stops the running automation (raw line 69). The annual dunning recipe places Mark invoice uncollectible after Cancel subscription (raw lines 110–117). The captured guide leaves execution of that later step unresolved.

- [[raw/stripe-changelog-acacia-2024-09-30-billing-due-date-webhooks-2026-11-07]] — Acacia invoice due and overdue webhook event types.

## Related Pages

- [[stripe-billing-automations]] — Rules, selection and workflow execution.
- [[stripe-billing-revenue-recovery]] — Billing recovery and separate retry tools.
- [[stripe-subscriptions]] — Subscription lifecycle.
- [[source-stripe-subscriptions-webhooks]] — General subscription event handling.

## Raw Sources

- [[raw/stripe-billing-automations-2026-11-07|Stripe guide captured November 7, 2026]]
