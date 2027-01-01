---
title: "Stripe — Create an application fee refund"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/fee_refunds/create"
raw_files:
  - "stripe-api-fee-refunds-create-2026-11-07.md"
tags: [stripe, api-v1, connect, application-fees, refunds]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/application_fees/{id}/refunds` for a previously collected Connect application fee with an unrefunded amount. The path requires the original application fee ID. Stripe returns funds to the Stripe account from which the fee was originally collected (raw lines 5–11, 15–19 and 36–42).

## Amount and failure

To request a partial refund, supply a positive integer `amount` in the smallest currency unit, at most the remaining unrefunded amount. Multiple partial refunds are possible until the fee is fully refunded. Once exhausted, the fee cannot be refunded again. Stripe documents errors for a fully refunded fee, an amount exceeding the remainder, or an invalid fee ID (raw lines 7–11 and 38–49).

## Result and related routes

Success returns an Application Fee Refund object. The illustrated request uses a secret-key placeholder and `Stripe-Version: 2026-10-28.endive`. The illustrative result is a `fee_refund` with a fee reference and nullable example balance transaction value (raw lines 15–34 and 47–49).

- [[source-stripe-api-application-fees]] — Connect fee lifecycle and events.
- [[stripe-refunds#Connect]] — Connect charge refunds and application fee context.
- [[stripe-multicapture#Partial Refunds Limitation]] — separately scoped multicapture guidance for refund and transfer flags.

## Raw Sources

- [[raw/stripe-api-fee-refunds-create-2026-11-07|Create an application fee refund, captured 2026-11-07]]
