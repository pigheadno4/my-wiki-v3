---
title: "Stripe — The Refund object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/refunds/object"
raw_files:
  - "stripe-api-refunds-object-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-07-29-adds-customer-and-payment-method-details-to-the-refunds-api-2026-11-07.md"
  - "stripe-changelog-clover-2025-10-29-stablecoin-refunds-reference-details-2026-11-07.md"
  - "stripe-api-refunds-object-2026-11-07.md"
tags: [stripe, api-v1, refunds, payments, connect]
---

## December 29, 2026 · The Refund object

The Refund object can identify the Connect application that created the refund through its nullable, expandable `application` field. This application can differ from the one on the associated Charge or PaymentIntent.

Use the Refund’s own `application` for creator attribution. A null value does not rule out creation by a Connect application.

On 2026-11-07, the attributes went directly from `amount` to `balance_transaction` (lines 45–49). On 2026-12-29, the reference adds `application` between them (lines 45–52). This documents a response field without establishing a rollout date or a new refund creation input.

Evidence — [[raw/stripe-api-refunds-object-2026-12-29|The Refund object, December 29]] · Attributes, lines 45–52, especially `application` at lines 48–49

Related — [[stripe]] · [[stripe-refunds]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. A [[stripe-refunds|Refund]] records an amount in the smallest currency unit and separately exposes nullable references to the refunded Charge or PaymentIntent and related balance transaction. The nullable `customer` and `customer_account` fields identify the Customer and account, respectively (lines 45–64 and 87–91).

### July 2026 Dahlia Refund customer and payment method details

The July 29, 2026 Dahlia changelog adds three readable Refund fields: `customer`, `customer_account` and `payment_method`. They identify the associated Customer, Account and PaymentMethod, respectively. Stripe describes these fields across `/v1/refunds` endpoints for linked and unlinked card refunds. The REST row lists the Refund object and direct REST upgrade uses `Stripe-Version: 2026-07-29.dahlia` (changelog raw lines 9–27 and 73–80).

The July field descriptions explicitly describe expanding `customer` and `payment_method` to full objects. Its Impact section also includes `customer_account` among the selectors for the `expand` array. The [November Refund reference](../../raw/stripe-api-refunds-object-2026-11-07.md#L60) marks `customer` and `payment_method` nullable and expandable and describes `customer_account` as a nullable string without an expandable annotation (November raw lines 60–64 and 90–91). These descriptions leave `customer_account` expansion and the returned shape unresolved. Availability on a refund does not establish non-null values, write inputs or a successful refund (changelog raw lines 9–27).

## Status and follow-up

- Nullable `status` can be `pending`, `requires_action`, `succeeded`, `failed`, or `canceled`. Nullable `pending_reason` distinguishes processing, insufficient funds, and a pending Charge. In `requires_action`, `next_action` describes what is needed to continue (lines 84–85, 93–98 and 117–118).
- A failed refund can have `failure_reason` and a `failure_balance_transaction` describing the adjustment that reverses the initial balance transaction. See lines 72–79 and [[source-stripe-refunds#Failed Refunds]] for failure context.
- The user-provided `reason` values are `duplicate`, `fraudulent`, and `requested_by_customer`. Stripe generates `expired_uncaptured_charge` internally (lines 103–109).

- [[raw/stripe-changelog-basil-2025-04-30-refund-pending-reason-2026-11-07]] — 2025-04-30.basil reference. Refund pending_reason and three documented returned reasons.

## Tracing and Connect

`destination_details` describes the refund transaction. The example shows a succeeded card Refund with an available acquirer reference number. See [[source-stripe-refunds#Refund Reference Numbers]] for tracing and [[source-stripe-refunds#Refunds That Require Action]] for the separate bank-details workflow (lines 9–35 and 69–70).

The object describes `source_transfer_reversal` as present only when the Charge came from another Stripe account. `transfer_reversal` applies only if the Charge was created using the destination parameter and identifies the reversal if the accompanying transfer reverses (lines 114–121). See [[source-stripe-refunds#Connect Behavior]].

- [[source-stripe-nz-becs-debit#March 2025 Basil New Zealand BECS Debit API support]] — 2025-03-31.basil reference. New Zealand BECS Debit historical API and capability additions.

- [[source-stripe-refunds#November 2025 Clover MB WAY and TWINT refund destination details]] — 2025-11-17.clover reference. Dated MB WAY and TWINT refund trace fields and distinct method support.

### October 2025 Clover stablecoin refund reference details

The October 29, 2025 Clover changelog says a stablecoin Refund reports the blockchain transaction hash in `destination_details.crypto.reference`. The REST table adds the `crypto` branch to the Refund response, and the prose’s deep reference link has a malformed `/api/refunds/objectapi/payment_intents.md` path. The prose identifies the nested field independently of that link. The direct REST upgrade pins `Stripe-Version: 2025-10-29.clover`. (Changelog raw lines 9–21 and 67–74.)

This is a tracing field distinct from card references and Refund status. The changelog does not specify when the hash becomes available or blockchain finality. See [[source-stripe-stablecoin-payments#Limit, refunds and disputes|stablecoin refund guidance]] and the [[source-stripe-api-changelog#2025-10-29.clover change notes|October Clover release section]].

## Raw Sources

- [[raw/stripe-api-refunds-object-2026-12-29|December 29, 2026 · The Refund object]]

- [[raw/stripe-changelog-dahlia-2026-07-29-adds-customer-and-payment-method-details-to-the-refunds-api-2026-11-07|July 2026 Dahlia Refund customer and payment method details changelog]]
- [[raw/stripe-changelog-clover-2025-10-29-stablecoin-refunds-reference-details-2026-11-07|October 29, 2025 Clover stablecoin refund reference details changelog]]
- [[raw/stripe-api-refunds-object-2026-11-07|The Refund object, captured 2026-11-07]]
