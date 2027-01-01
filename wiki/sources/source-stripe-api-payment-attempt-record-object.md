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

- [[source-stripe-ideal#November 2025 Clover iDEAL transaction ID]] — 2025-11-17.clover reference. Dated iDEAL transaction ID readback and operation matrix.

- [[source-stripe-api-payment-record-object#December 2025 Clover Payment Record card details]] — 2025-12-15.clover reference. Dated Payment Record card details and separately scoped Payment Attempt Record.

- [[source-stripe-bank-debits#December 2025 Clover expected bank debit date fields]] — 2025-12-15.clover reference. Dated expected debit date readback for supported bank debits.

- [[source-stripe-api-payment-record-object#February 2026 Clover Boleto tax ID readback nullability]] — 2026-02-25.clover reference. Dated nullable Boleto tax ID on Payment Record and Payment Attempt Record.

- [[source-stripe-api-charges-object#March 2026 Dahlia Tempo crypto network]] — 2026-03-25.dahlia reference. Dated Tempo enum on Charge and external payment record readback.

- [[source-stripe-api-payment-record-object#March 2026 Dahlia Payment Record card nullability and 3D Secure]] — 2026-03-25.dahlia reference. Dated Payment Record and attempt card fields and 3D Secure readback.

- [[source-stripe-api-payment-record-object#September 2026 Endive 3D Secure versions on Payment Records]] — 2026-09-30.endive reference. Dated Payment Record and Payment Attempt Record 3D Secure versions.

- [[source-stripe-api-payment-record-object#September 2026 Endive MoMo payment record details]] — 2026-09-30.endive reference. Dated MoMo PaymentRecord and PaymentAttemptRecord details.

- [[source-stripe-api-payment-record-object#September 2026 Endive Link funding source groups on Payment Records]] — 2026-09-30.endive reference. Dated Link funding source group on Payment Record response resources.

- [[source-stripe-payment-intents#September 2026 preview card-on-file usage indicators]] — The September preview separately documents client/server request scope and again lists stored credential usage in the returned record details.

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
