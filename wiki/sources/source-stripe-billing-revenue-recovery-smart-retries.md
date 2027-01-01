---
title: "Stripe Billing Revenue Recovery Smart Retries"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/revenue-recovery/smart-retries"
raw_files:
  - "stripe-billing-revenue-recovery-smart-retries-2026-12-29.md"
  - "stripe-billing-revenue-recovery-smart-retries-2026-11-07.md"
tags: [stripe, billing, revenue-recovery, smart-retries, invoices]
---

## December 29, 2026 · Automate payment retries

Stripe Billing can automatically retry failed subscription and invoice payments, including subscriptions created with Payment Links. Local payment methods require their own retry settings, and unsupported methods such as Cash App Pay and Amazon Pay proceed immediately to the configured failure outcome after one failed attempt.

- Configure subscription retries under Billing → Revenue recovery → Retries and one-time invoice retries under Settings → Billing → Invoices → Advanced invoicing features. New accounts default to up to eight Smart Retries within two weeks. Custom schedules allow up to three retries with delays measured from the previous attempt.
- Enable supported local methods separately for recurring invoices, one-off invoices or both. For insufficient funds, New Zealand BECS allows one retry within 5 calendar days and PayTo allows four within 30 calendar days. Payments can still fail, and Stripe disclaims responsibility for losses if it skips a local payment retry.

On November 7, 2026, the insufficient-funds table listed one New Zealand BECS retry within 30 days and omitted PayTo (lines 100–109). On December 29, 2026, it lists one New Zealand BECS retry within 5 calendar days and adds PayTo with four retries within 30 calendar days (lines 108–118). December explicitly includes Payment Links subscriptions, distinguishes local settings from card policy and explains the immediate failure outcome for unsupported methods (November lines 9–20, 94–100 and December lines 9–25, 98–106). The new-account default and custom retry cap remain unchanged (November lines 45, 75 and December lines 49, 79).

Evidence — [[raw/stripe-billing-revenue-recovery-smart-retries-2026-12-29|Automate payment retries, December 29]] · Configure retries, lines 19–25. Smart Retries and Webhook events, lines 40–59. Custom retry schedule, lines 77–96. Retry local payment methods, lines 98–118.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] [[stripe-billing-revenue-recovery|Billing Revenue Recovery]] guide documents automatic retries for failed subscription and invoice payments. Recurring subscriptions use the Billing Revenue Recovery settings, while one-time invoices use the separate advanced invoicing settings. Smart Retries selects retry times within configured attempt and duration limits. The guide gives new Stripe accounts a default of up to eight retries within two weeks. The custom schedule allows up to three retries with a specified delay after the previous attempt (raw lines 7–13, 36–47 and 73–79).

- [[source-stripe-invoicing-automatic-collection#November 2026 one-off invoice recovery]] — Standalone invoice retry settings, communications and collection constraints.

## Payment method priority and retry execution

Stripe uses the first available method in order (raw lines 22–34).

1. `subscription.default_payment_method`.
2. `subscription.default_source`.
3. `customer.invoice_settings.default_payment_method` for a Customer, or `configuration.customer.billing.default_payment_method` for a customer-configured Account.
4. Legacy `customer.default_source`.

Update the field that supplied the failed method. Changing the Customer default does not override a failing Subscription default. Stripe lists no available method, hard declines, India-issued cards and disconnected Connect accounts as reasons a payment is not retried. After a hard decline, scheduling and `attempt_count` can continue. Stripe only executes after detecting a new method, and skipped attempts create no Charge. The guide uses `invoice.payment_failed` for failure and attempt updates. For Automations, look for `next_payment_attempt` in `invoice.updated` (raw lines 15–20 and 49–79).

## Outcomes and local debit

The post-recovery policy can cancel, mark unpaid, leave past due or pause an eligible subscription. Unpaid continues generating draft invoices. Past due continues generating invoices and charging as configured. Paused generates no new subscription invoices until resumption. The guide describes pausing eligible subscriptions after the first renewal payment failure or after exhausting retries. After the final payment attempt, Stripe makes no further payment attempts for that retry sequence. Changing subscription retry settings affects future retries only (raw lines 81–92).

The local payment-method section has separate retry settings for recurring and one-off invoices. The table lists ACH, Canadian PAD, AU BECS, Bacs, NZ BECS and SEPA Direct Debit at general availability for insufficient funds. ACH allows up to two retries in 40 days. The other rows use 30 days, with caps of one, four, two, one and two respectively. Check the method-specific mandate and retry guidance (raw lines 94–109).

- [[source-stripe-get-started-use-cases-invoices#November 2026 Stripe Dashboard invoicing use case]] — Dashboard invoice use case and US hosted payment scheduling scope.

- [[source-stripe-invoicing-no-code-guide#November 2026 no-code Stripe Invoicing]] — No-code invoice setup and separate collection, retries and reconciliation paths.

## Related Pages

- [[stripe-billing-revenue-recovery]] — Billing retries and recovery.
- [[source-stripe-billing-automations]] — Segment-specific retries and webhook-field placement.
- [[source-stripe-billing-revenue-recovery-smart-retries-pause-on-payment-failure]] — Pause eligibility and resume behavior.
- [[source-stripe-billing-revenue-recovery-smart-retries-signal]] — Separate Smart Retries Signal.
- [[stripe-subscriptions]] — Subscription lifecycle.
- [[source-stripe-off-session-payments-api]] — Separate Off-Session Payments API.

## Raw Sources

- [[raw/stripe-billing-revenue-recovery-smart-retries-2026-12-29|December 29, 2026 · Automate payment retries]]

- [[raw/stripe-billing-revenue-recovery-smart-retries-2026-11-07|Stripe guide captured November 7, 2026]]
