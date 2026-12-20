---
title: "Stripe — Capture a PaymentIntent"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payment_intents/capture"
raw_files:
  - "stripe-api-payment-intents-capture-2026-11-07.md"
tags: [stripe, api-v1, payment-intents, authorization, capture]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/payment_intents/{id}/capture` for an existing uncaptured [[stripe-payment-intents|PaymentIntent]] in `requires_capture`. It says uncaptured intents are canceled a set time after creation, seven days by default. See [[source-stripe-auth-and-capture|Authorization and capture]] for the separate payment-method authorization windows (raw lines 5–11 and 22–26).

## Capture amount and finality

With `amount_to_capture` omitted, the endpoint uses the full `amount_capturable`. The generic parameter description caps an explicit amount at the original amount. Use [[source-stripe-overcapture|Overcapture]] for the separate feature-specific eligibility and amount rules (raw lines 85–86).

`final_capture` defaults to true. When multicapture is available, false retains the remaining uncaptured funds for later requests. The generic Returns section describes `succeeded` for a capturable intent and errors for a non-capturable intent or invalid amount. It does not detail non-final status; see the separate [[source-stripe-multicapture|Multicapture guide]] for that flow (raw lines 91–92 and 118–120).

- [[source-stripe-refunds#March 2025 Basil partial capture and cancellation refund changes]] — 2025-03-31.basil reference. Partial capture and cancellation Refund, Charge, balance and event changes.

## Other request boundaries

- `application_fee_amount` is capped at the amount captured. `transfer_data` can create a transfer after capture (raw lines 88–89 and 115–116).
- `statement_descriptor` is for non-card charges. Supplying it for a card charge returns an error. Card charges use `statement_descriptor_suffix`, appended to the account descriptor prefix (raw lines 103–113).

The `2026-10-28.endive` example uses a required PaymentIntent ID. The setup shows a create call without showing separate authorization. Its non-live response shows a succeeded intent with `capture_method=automatic` and a different amount from the setup. The fixtures do not demonstrate the required pre-capture state or a continuous transaction (raw lines 13–80). See the [[source-stripe-api-charges-object|Charge object reference]] for Charge-specific capture data and [[source-stripe-legacy-apis#Capture a legacy Charge API|Capture a legacy Charge]] for the separate Charge capture operation.

- [[source-stripe-checkout-collect-taxes#November 2025 Clover automatic PaymentIntent tax commitment]] — 2025-11-17.clover reference. Dated integrated tax commitment at PaymentIntent capture and Tax Association announcement.

## Raw Sources

- [[raw/stripe-api-payment-intents-capture-2026-11-07|Capture a PaymentIntent API, captured 2026-11-07]]
