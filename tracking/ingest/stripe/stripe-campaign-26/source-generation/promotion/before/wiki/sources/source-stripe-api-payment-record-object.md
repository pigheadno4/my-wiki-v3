---
title: "Stripe — Payment Record object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payment-record/object"
raw_files:
  - "stripe-api-payment-record-object-2026-11-07.md"
tags: [stripe, api-v1, payment-records, orchestration, reconciliation]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines the Payment Record and its nullable `latest_payment_attempt_record`. This ID points to the latest attached attempt. Follow the [[source-stripe-api-payment-attempt-record-object|Payment Attempt Record reference]] for the individual attempt and [[source-stripe-payment-records#Three-level history|Payment Records guide]] for the record hierarchy (raw lines 63–69 and 113–117).

- [[source-stripe-payment-records#August 2025 preview Payment Records field migration]] — 2025-08-27.preview reference. Dated Payment Record and Payment Attempt Record field migration.

## Amounts and reporting

The schema distinguishes the intended `amount` from the initially requested `amount_requested`. It separately records portions authorized to be guaranteed, canceled or no longer intended for collection, failed, guaranteed by the provider, and refunded. These fields describe different payment outcomes; the guarantee field does not establish settlement (raw lines 71–90).

`reported_by` distinguishes `self` and `stripe`. The object separately describes processor and payment method details, optional customer presence, and the nullable ID of the Connect application that created the record (raw lines 92–108 and 122–138).

The JSON example labels itself live mode and uses a custom method and processor. It shows a positive authorized portion and zero guaranteed. It omits fields that the attribute list describes, including `amount` and `reported_by`. Use the definitions for field meanings without treating the fixture as an observed transaction or a complete response contract (raw lines 9–61, 71–90 and 128–135).

## Related

- [[stripe-orchestration]] — Orchestration processor and reporting context.
- [[source-stripe-payment-records]] — Separate reporting, retrieval and preview entry workflows.

## Raw Sources

- [[raw/stripe-api-payment-record-object-2026-11-07|Payment Record object API, captured 2026-11-07]]
