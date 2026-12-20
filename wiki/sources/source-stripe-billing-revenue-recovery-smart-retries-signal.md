---
title: "Stripe Billing Smart Retries Signal"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/revenue-recovery/smart-retries-signal"
raw_files:
  - "stripe-billing-revenue-recovery-smart-retries-signal-2026-11-07.md"
tags: [stripe, billing, smart-retries, card-payments, thin-events]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] [[stripe-billing-revenue-recovery|Revenue Recovery]] guide describes Smart Retries Signal, a private preview for merchants that manage retries of recurring card payments. Stripe evaluates the likelihood that another attempt will succeed and sends a notification when it predicts a favorable time. The merchant executes the retry. The separate Smart Retries guide covers Stripe-managed automatic retries (raw lines 7–17).

## Prerequisites and workflow

Use the Payment Intents API for recurring card payments, configure an HTTPS webhook endpoint for v2 thin events, and remove enrolled payments from the ordinary retry schedule. Create a `PaymentRetryEvaluation` for a failed payment. Stripe evaluates authorization patterns and sends a webhook when it considers a retry likely to succeed. The guide instructs the merchant to retry immediately after receiving it (raw lines 27–40).

When retrying the same PaymentIntent, Stripe detects the outcome and decides whether more evaluation is needed. When retrying a different PaymentIntent, update the evaluation to reference the PaymentIntent used for the retry (raw lines 42–47).

## Related Pages

- [[stripe-billing-revenue-recovery]] — Retry and recovery tools.
- [[source-stripe-billing-revenue-recovery-smart-retries]] — Stripe-managed retry schedules.
- [[stripe-payment-intents]] — PaymentIntent lifecycle.
- [[stripe-thin-events#Payload and retrieval]] — Core v2 thin notifications.
- [[stripe-event-destinations]] — Event destination and delivery configuration.

## Raw Sources

- [[raw/stripe-billing-revenue-recovery-smart-retries-signal-2026-11-07|Stripe guide captured November 7, 2026]]
