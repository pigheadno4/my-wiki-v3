---
title: "Stripe — The Refund object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/refunds/object"
raw_files:
  - "stripe-api-refunds-object-2026-11-07.md"
tags: [stripe, api-v1, refunds, payments, connect]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. A [[stripe-refunds|Refund]] records an amount in the smallest currency unit and separately exposes nullable references to the refunded Charge or PaymentIntent and related balance transaction. The nullable `customer` and `customer_account` fields identify the Customer and account, respectively (lines 45–64 and 87–91).

## Status and follow-up

- Nullable `status` can be `pending`, `requires_action`, `succeeded`, `failed`, or `canceled`. Nullable `pending_reason` distinguishes processing, insufficient funds, and a pending Charge. In `requires_action`, `next_action` describes what is needed to continue (lines 84–85, 93–98 and 117–118).
- A failed refund can have `failure_reason` and a `failure_balance_transaction` describing the adjustment that reverses the initial balance transaction. See lines 72–79 and [[source-stripe-refunds#Failed Refunds]] for failure context.
- The user-provided `reason` values are `duplicate`, `fraudulent`, and `requested_by_customer`. Stripe generates `expired_uncaptured_charge` internally (lines 103–109).

- [[raw/stripe-changelog-basil-2025-04-30-refund-pending-reason-2026-11-07]] — 2025-04-30.basil reference. Refund pending_reason and three documented returned reasons.

## Tracing and Connect

`destination_details` describes the refund transaction. The example shows a succeeded card Refund with an available acquirer reference number. See [[source-stripe-refunds#Refund Reference Numbers]] for tracing and [[source-stripe-refunds#Refunds That Require Action]] for the separate bank-details workflow (lines 9–35 and 69–70).

The object describes `source_transfer_reversal` as present only when the Charge came from another Stripe account. `transfer_reversal` applies only if the Charge was created using the destination parameter and identifies the reversal if the accompanying transfer reverses (lines 114–121). See [[source-stripe-refunds#Connect Behavior]].

- [[source-stripe-nz-becs-debit#March 2025 Basil New Zealand BECS Debit API support]] — 2025-03-31.basil reference. New Zealand BECS Debit historical API and capability additions.

## Raw Sources

- [[raw/stripe-api-refunds-object-2026-11-07|The Refund object, captured 2026-11-07]]
