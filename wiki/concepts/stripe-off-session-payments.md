---
title: "Stripe Off-Session Payments API"
type: concept
category: technology
tags: [stripe, off-session, recurring, smart-retries, multi-processor, v2-api]
---

## Overview

The Off-Session Payments API lets you initiate recurring and unscheduled payments using saved payment methods, with retries for eligible payments. The November 7 overview described a private preview and an access request. The [[source-stripe-off-session-payments-api#December 29, 2026 · The Off-Session Payments API|December 29 guide]] omits that wording and shows a preview API version. Access and rollout remain unconfirmed. See also the separate Orchestration route.

## Key Features

**November 2026 retry guidance.** `retry_details.retry_strategy=best_available` requests an eligible retry strategy. The response can show `smart` for AI-based Smart Retries, `scheduled` for a custom schedule, or `heuristic` for Direct Debit. A payment can enter `pending_retry`. Hard declines such as `authentication_required` prevent automatic retry. See [[source-stripe-off-session-payments-api#Retry strategy|the dated strategy comparison]].

**Multi-processor routing**: The May overview described routing to supported processors. The November overview omits that paragraph, while the separate November guide documents an opted-in, card-only Orchestration path that excludes Smart Retries.

## API (v2 namespace)

The December 29 HTTP example for `2026-12-16.preview` nests the value and currency under `raw_amount.amount` and sets `payment_method_options.card.stored_credential_usage` to `recurring` and `retries.enabled` to `true`. This documents a different example. It does not establish an SDK change or required migration. See [[source-stripe-off-session-payments-api#December 29, 2026 · The Off-Session Payments API|December 29 guide]].

The following JavaScript illustration uses the earlier request shape with `amount`, `cadence` and `retry_details.retry_strategy` shown in the November overview.

```js
stripe.v2.payments.offSessionPayments.create({
  amount: { value: 1000, currency: 'usd' },
  customer: 'cus_xxx',
  payment_method: 'pm_xxx',
  cadence: 'recurring',
  retry_details: { retry_strategy: 'best_available' },
})
```

The May guide links the [preview API reference](https://docs.stripe.com/api/v2/payments/off-session-payments/object.md?api-version=preview). The [[source-stripe-off-session-payments-api#Create an off-session payment|dated request examples]] distinguish the November overview's `2026-04-22.preview` from the integration guide's `2026-08-26.preview` payment request and `2026-10-28.preview` event destination example.

## Workflow

1. Obtain explicit consent to save the customer’s payment method and charge it off-session. Record and retain the written agreement covering the transactions, timing, frequency, amount calculation and, for subscriptions, the cancellation policy. Charge only within the agreed terms. Save the method using Checkout Sessions, Payment Intents or Setup Intents. See [[stripe-saved-payment-methods]] and the [[source-stripe-off-session-payments-api#December 29, 2026 · The Off-Session Payments API|December 29 guide]].
2. Pass the saved `payment_method` ID to the Off-Session Payments API
3. For direct creation, Stripe attempts authorization after returning the create response. For [[source-stripe-payments-off-session-payments-batch-payments#December 29, 2026 · Process off-session payments in bulk|bulk payments]], Stripe attempts authorization while processing each batch line. The result is a snapshot after the initial attempt. Eligible retries can continue after batch completion. A separate v2 event destination reports authorization attempts and outcomes. The [[source-stripe-off-session-payments-api#December 29, 2026 · How Off-Session Payments work|December 29 integration guide]] ties fulfillment to `v2.payments.off_session_payment.succeeded`. For ACH and SEPA Direct Debit, submission to the network is not success. Stripe sends the event once the debit is guaranteed. A later return or dispute is still possible. The [[source-stripe-off-session-payments-api#December 29, 2026 · Migrate from Payment Intents to the Off-Session Payments API|December 29 migration guide]] rules out manual capture. For delayed capture use Payment Intents with `capture_method=manual`. See [[source-stripe-off-session-payments-api#Asynchronous attempts and outcomes|the November event and capture guidance]] for historical context.

## Relationship to Orchestration

The November companion describes [[stripe-orchestration|Orchestration]] for Off-Session Payments as a separate card-only routing path with access to both previews, an onboarded processor, an active configuration and per-request opt-in. It excludes Connect, raw card data and Smart Retries. A routing rule can name an optional retry processor. See [[source-stripe-off-session-payments-api#Separate Orchestration path|the dated routing scope]].

- [[source-stripe-billing-revenue-recovery-smart-retries]] — Billing revenue recovery smart retries.

## Sources

- [[source-stripe-off-session-payments-api#November 2026 · payments/off-session-payments/integrate-with-off-session-payments]] — November 2026 v2 preview integration guide covering supported payment methods, asynchronous events, retry controls, terminal recovery and sandbox testing.
- [[source-stripe-off-session-payments-api#November 2026 · payments/off-session-payments/migrate-from-payment-intents]] — November 2026 migration guide for direct off-session Payment Intents integrations, covering v2 request mapping, retry defaults, webhook verification and sandbox testing.

> [!warning] Contradiction
> The November migration guide required `2026-04-22.preview` for payment requests, while the integration guide specified `2026-08-26.preview`. The captures do not reconcile the difference. See [[source-stripe-off-session-payments-api#November 2026 · payments/off-session-payments/migrate-from-payment-intents]].

- [[source-stripe-off-session-payments-api#November 2026 · payments/off-session-payments/smart-retries]] — November 2026 Off-Session Payments Smart Retries guide covering policy limits, strategy selection, ACH Direct Debit setup, retry events and hard declines.

- [[source-stripe-off-session-payments-api]] — overview: features, API, compatible APIs, compliance

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-12-16-adds-off-session-payments-resource-in-api-v2-public-preview#December 29, 2026 · Adds the Off Session Payments v2 API|Adds the Off Session Payments v2 API]] — Stripe’s `2026-12-16.preview` release note introduces v2 `OffSessionPayment` and covers migration from `Payment Intents` and REST and SDK upgrades.

- [[source-stripe-off-session-payments-api#December 29, 2026 · How Off-Session Payments work|How Off-Session Payments work]] — Stripe’s server-side Off-Session Payments integration guide for API v2 `2026-12-16.preview` or later covers saved payment methods, Connect direct charges only, asynchronous outcomes and retry controls.
- [[source-stripe-off-session-payments-api#December 29, 2026 · Migrate from Payment Intents to the Off-Session Payments API|Migrate from Payment Intents to the Off-Session Payments API]] — Stripe migration guide for direct off-session `Payment Intents` integrations moving to `2026-12-16.preview` or later, covering automatic capture, asynchronous outcomes and duplicate prevention during cutover.
- [[source-stripe-payments-off-session-payments-orchestration#December 29, 2026 · Route off-session payments with Orchestration|Route off-session payments with Orchestration]] — Stripe Orchestration private-preview guide for routing off-session card payments, with a `2026-12-16.preview` server-side example and post-attempt Dashboard and `PaymentRecord` checks.
- [[source-stripe-off-session-payments-api#December 29, 2026 · Smart Retries on Off-Session Payments|Smart Retries on Off-Session Payments]] — Stripe Off-Session Payments Smart Retries guide covering Dashboard policies, the `2026-12-16.preview` creation example, Direct Debit retries and failure tracking.

- [[source-stripe-payments-off-session-payments-batch-payments#December 29, 2026 · Process off-session payments in bulk|Process off-session payments in bulk]] — Stripe Batch Jobs API private-preview guide for bulk off-session payments, including Connect account selection, `2026-12-16.preview` or later for job creation, final payment tracking and duplicate prevention.

- [[source-stripe-off-session-payments-api#December 29, 2026 · The Off-Session Payments API|The Off-Session Payments API]] — Stripe Off-Session Payments overview covering consent to save and charge a payment method off-session and the `2026-12-16.preview` recurring card request example.
