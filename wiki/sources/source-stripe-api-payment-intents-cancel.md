---
title: "Stripe — Cancel a PaymentIntent"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payment_intents/cancel"
raw_files:
  - "stripe-api-payment-intents-cancel-2026-11-07.md"
tags: [stripe, api-v1, payment-intents, cancellation, checkout]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/payment_intents/{id}/cancel`. A [[stripe-payment-intents|PaymentIntent]] can be canceled in `requires_payment_method`, `requires_capture`, `requires_confirmation` or `requires_action`, and rarely in `processing`. See [[source-stripe-payment-intents#Lifecycle and cancellation]] for the limited processing-cancellation window (raw lines 5–7 and 22–26).

- [[raw/stripe-changelog-clover-2025-09-30-stablecoin-payments-processing-status-2026-11-07]] — 2025-09-30.clover reference. Dated crypto PaymentIntent processing and cancellation exception.

## Cancellation effects and Checkout

After cancellation, the intent makes no additional charges. In `requires_capture`, the reference says the remaining `amount_capturable` is automatically refunded. Direct cancellation of a Checkout Session's PaymentIntent is allowed only in `requires_capture`. Otherwise use [[source-stripe-api-checkout-sessions-expire|Checkout Session expiration]]. This is the narrow PaymentIntent cancellation exception to the broader wording in the [[source-stripe-api-checkout-sessions-object#Intent control and cancellation|Checkout Session object reference]] (raw lines 9–11).

The Cancel reference says that operations on the canceled intent fail. The separate November Retrieve reference describes a general valid-ID return and a scoped publishable-key response, and its example has `status=requires_payment_method`. The two captures leave read-only retrieval for a canceled intent unresolved (Cancel raw line 9 and [Retrieve capture](../../raw/stripe-api-payment-intents-retrieve-2026-11-07.md#L90-L100), lines 5–11 and 84).

- [[source-stripe-refunds#March 2025 Basil partial capture and cancellation refund changes]] — 2025-03-31.basil reference. Partial capture and cancellation Refund, Charge, balance and event changes.

## Request and return

Supply the PaymentIntent ID. Optional `cancellation_reason` accepts `abandoned`, `duplicate`, `fraudulent` or `requested_by_customer`. Success returns the PaymentIntent. Repeating cancellation on an already canceled intent, or attempting it in a non-cancelable state, returns an error (raw lines 90–105).

The `2026-10-28.endive` example creates an intent before issuing the cancel request. Its non-live response shows `canceled` and zero capturable amount (raw lines 13–88). See [[source-stripe-auth-and-capture]] for the separate authorization hold and expiry paths.

## Raw Sources

- [[raw/stripe-api-payment-intents-cancel-2026-11-07|Cancel a PaymentIntent API, captured 2026-11-07]]
