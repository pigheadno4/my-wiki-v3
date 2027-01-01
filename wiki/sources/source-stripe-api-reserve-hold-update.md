---
title: "Stripe — Update a Reserve Hold"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reserve/hold/update"
raw_files:
  - "stripe-api-reserve-hold-update-2026-12-29.md"
  - "stripe-api-reserve-hold-update-2026-11-07.md"
tags: [stripe, api-v1, connect, reserves, reserve-holds]
---

## December 29, 2026 · Update a ReserveHold

`POST /v1/reserve/holds/{id}` updates a ReserveHold’s release schedule or metadata and returns the updated object. Callers can’t update a ReserveHold created by Stripe.

The ReserveHold `id` is required. Both `release_schedule` and `metadata` are optional. Posting an empty value to a metadata key removes that key, while posting an empty value to `metadata` removes all keys.

On 2026-11-07, line 7 described the update without a creator restriction. On 2026-12-29, line 7 explicitly excludes Stripe-created ReserveHolds. The parameters and return description are unchanged (both captures, lines 47–60).

Evidence — [[raw/stripe-api-reserve-hold-update-2026-12-29|Update a ReserveHold, December 29]] · Lines 5–7 for update eligibility, 11–45 for the connected-account example and 47–60 for parameters and returns.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/reserve/holds/{id}` requires a Reserve Hold ID. It updates the release schedule or metadata and returns the updated Hold. An empty value clears a metadata key, or all keys when sent for `metadata` itself (lines 5–7 and 47–60).

## Example scope

The `2026-10-28.endive` example sends a connected-account `Stripe-Account` header and updates `release_schedule[release_after]` and a metadata key. Its non-live standalone Hold response shows the supplied `release_after` and a separate later `scheduled_release`. The capture leaves the schedule calculation and supported Hold states unspecified (lines 11–45).

## Related Pages

- [[stripe-reserves]] and [[source-stripe-api-reserve-hold-object]] — Reserves and Hold fields.
- [[source-stripe-api-reserve-release-create]] and [[source-stripe-api-reserve-release-object]] — separate Reserve Release operation and resource.

## Raw Sources

- [[raw/stripe-api-reserve-hold-update-2026-12-29|December 29, 2026 · Update a ReserveHold]]

- [[raw/stripe-api-reserve-hold-update-2026-11-07|Update a ReserveHold, captured 2026-11-07]]
