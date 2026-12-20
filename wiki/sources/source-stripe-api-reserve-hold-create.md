---
title: "Stripe — Create a Reserve Hold"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reserve/hold/create"
raw_files:
  - "stripe-api-reserve-hold-create-2026-11-07.md"
tags: [stripe, api-v1, connect, reserves, reserve-holds]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/reserve/holds` creates a Reserve Hold and returns a [[source-stripe-api-reserve-hold-object|Reserve Hold object]]. Supply a positive integer `amount` in the smallest currency unit, a supported lowercase `currency`, and a `release_schedule` object. Optional `source_type` selects the source balance (`bank_account`, `card`, or `fpx`) and defaults to `card` (lines 46–69).

## Release timing and example

The `2026-10-28.endive` example uses `Stripe-Account` for a connected account. It sends `release_schedule[release_after]` and illustrates a different response `scheduled_release` value alongside the supplied `release_after`. The non-live result shows `reason: standalone`, no Reserve Plan or source Charge, and `source_type: card`. The illustration leaves schedule calculation and general connected-account eligibility unspecified (lines 11–44).

## Related Pages

- [[stripe-reserves]] and [[source-stripe-api-reserves]] — Reserves concepts and API routes.
- [[source-stripe-api-balance]] — Balance API context.
- [[source-stripe-radar-for-platforms]] — separate platform Dashboard actions.

## Raw Sources

- [[raw/stripe-api-reserve-hold-create-2026-11-07|Create a ReserveHold, captured 2026-11-07]]
