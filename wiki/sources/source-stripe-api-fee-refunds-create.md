---
title: "Stripe — Create an application fee refund"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/fee_refunds/create"
raw_files:
  - "stripe-api-fee-refunds-create-2026-12-29.md"
  - "stripe-api-fee-refunds-create-2026-11-07.md"
tags: [stripe, api-v1, connect, application-fees, refunds]
---

## December 29, 2026 · Create an application fee refund

`POST /v1/application_fees/{id}/refunds` returns all or part of a previously collected application fee to the Stripe account from which it was collected. Success returns an `Application Fee Refund` object.

Use the original application fee ID. For a partial refund, supply a positive integer `amount` in the smallest currency unit. Repeat partial refunds only while an unrefunded balance remains. An excessive `amount` or invalid fee ID raises an error.

On 2026-11-07, the introduction identified both fully refunded fees and excessive amounts as errors, while Returns listed already-refunded fees and invalid IDs (lines 9–11, 47–49). On 2026-12-29, Returns explicitly lists excessive amounts and invalid IDs, and the introduction still rules out further refunds once the fee is exhausted (lines 9–11, 47–49). The parameters and remaining-amount limit are unchanged (both captures, lines 38–45). The curl example adds a trailing colon after the secret key and changes `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` (both captures, lines 16–18).

Evidence — [[raw/stripe-api-fee-refunds-create-2026-12-29|Create an application fee refund, December 29]] · 2026-12-29 lines 7–11, Request lines 15–19, Parameters lines 38–45 and Returns lines 47–49.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-api-fee-refunds-create-2026-12-29|December 29, 2026 · Create an application fee refund]]

- [[raw/stripe-api-fee-refunds-create-2026-11-07|Create an application fee refund, captured 2026-11-07]]
