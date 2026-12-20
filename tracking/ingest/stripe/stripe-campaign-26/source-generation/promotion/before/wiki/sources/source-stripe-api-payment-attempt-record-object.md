---
title: "Stripe — Payment Attempt Record object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payment-attempt-record/object"
raw_files:
  - "stripe-api-payment-attempt-record-object-2026-11-07.md"
tags: [stripe, payment-records, payment-attempt-records, payments, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes `payment_attempt_record`. The nullable `payment_record` identifies its parent Payment Record. The separate nullable `application` identifies the Connect application that created it. `reported_by` distinguishes reporting by `self` from reporting by `stripe`. Customer presence and payment-method and processor details are separate fields (raw lines 63–69, 92–108 and 119–138).

- [[source-stripe-payment-records#August 2025 preview Payment Records field migration]] — 2025-08-27.preview reference. Dated Payment Record and Payment Attempt Record field migration.

## Attempt amounts

| Field | Recorded amount |
| --- | --- |
| `amount` | Intended for collection. |
| `amount_requested` | Initially requested. |
| `amount_authorized` | Portion authorized to be guaranteed by the provider. |
| `amount_guaranteed` | Portion actually guaranteed by the provider. |
| `amount_canceled` | Portion canceled or no longer intended for collection. |
| `amount_failed` | Portion that failed to be collected. |
| `amount_refunded` | Amount refunded to the customer. |

See raw lines 71–90 and the nested field query links. Authorization and the guaranteed amount describe different states. The example marked `livemode=true` shows a nonzero authorized amount and zero guaranteed, with a custom method and processor. It omits `amount` and `reported_by`, both listed in the attributes. It does not establish how these amounts reconcile or show observed settlement (raw lines 9–61).

## Related

- [[source-stripe-payment-records#Three-level history]] and [[source-stripe-payment-records#Retrieve records, attempts and entries]] — parent records, attempts and retrieval.
- [[source-stripe-subscriptions-third-party]] — Billing with third-party payment processors.
- [[stripe-orchestration#New API Objects (Breaking Change)]] — attempt records in the Orchestration context.

## Raw Sources

- [[raw/stripe-api-payment-attempt-record-object-2026-11-07|Payment Attempt Record object, captured 2026-11-07]]
