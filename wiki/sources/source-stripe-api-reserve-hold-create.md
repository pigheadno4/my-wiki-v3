---
title: "Stripe — Create a Reserve Hold"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reserve/hold/create"
raw_files:
  - "stripe-api-reserve-hold-create-2026-12-29.md"
  - "stripe-api-reserve-hold-create-2026-11-07.md"
tags: [stripe, api-v1, connect, reserves, reserve-holds]
---

## December 29, 2026 · Create a ReserveHold

`POST /v1/reserve/holds` creates a `ReserveHold` on a connected account and returns the object. The request example identifies the account with `Stripe-Account`.

Supply a positive integer `amount` in the smallest currency unit, a supported lowercase three-letter ISO `currency` code and a `release_schedule` object. Optional `source_type` selects `bank_account`, `card` or `fpx` and defaults to `card`.

On 2026-11-07, the description said only to create a `ReserveHold`, while the `2026-10-28.endive` example already used `Stripe-Account` (lines 7–18). On 2026-12-29, the description explicitly names the connected account and the example uses `2026-12-16.endive` (lines 7–18). The response example, parameters and return contract are unchanged (both captures, lines 21–69).

Evidence — [[raw/stripe-api-reserve-hold-create-2026-12-29|Create a ReserveHold, December 29]] · Lines 7–18 for connected-account scope and request, 21–44 for the non-live response example and 46–69 for parameters and return value.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/reserve/holds` creates a Reserve Hold and returns a [[source-stripe-api-reserve-hold-object|Reserve Hold object]]. Supply a positive integer `amount` in the smallest currency unit, a supported lowercase `currency`, and a `release_schedule` object. Optional `source_type` selects the source balance (`bank_account`, `card`, or `fpx`) and defaults to `card` (lines 46–69).

## Release timing and example

The `2026-10-28.endive` example uses `Stripe-Account` for a connected account. It sends `release_schedule[release_after]` and illustrates a different response `scheduled_release` value alongside the supplied `release_after`. The non-live result shows `reason: standalone`, no Reserve Plan or source Charge, and `source_type: card`. The illustration leaves schedule calculation and general connected-account eligibility unspecified (lines 11–44).

## Related Pages

- [[stripe-reserves]] and [[source-stripe-api-reserves]] — Reserves concepts and API routes.
- [[source-stripe-api-balance]] — Balance API context.
- [[source-stripe-radar-for-platforms]] — separate platform Dashboard actions.

## Raw Sources

- [[raw/stripe-api-reserve-hold-create-2026-12-29|December 29, 2026 · Create a ReserveHold]]

- [[raw/stripe-api-reserve-hold-create-2026-11-07|Create a ReserveHold, captured 2026-11-07]]
