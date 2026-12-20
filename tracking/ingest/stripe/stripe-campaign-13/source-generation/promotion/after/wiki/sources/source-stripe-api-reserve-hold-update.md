---
title: "Stripe — Update a Reserve Hold"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reserve/hold/update"
raw_files:
  - "stripe-api-reserve-hold-update-2026-11-07.md"
tags: [stripe, api-v1, connect, reserves, reserve-holds]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/reserve/holds/{id}` requires a Reserve Hold ID. It updates the release schedule or metadata and returns the updated Hold. An empty value clears a metadata key, or all keys when sent for `metadata` itself (lines 5–7 and 47–60).

## Example scope

The `2026-10-28.endive` example sends a connected-account `Stripe-Account` header and updates `release_schedule[release_after]` and a metadata key. Its non-live standalone Hold response shows the supplied `release_after` and a separate later `scheduled_release`. The capture leaves the schedule calculation and supported Hold states unspecified (lines 11–45).

## Related Pages

- [[stripe-reserves]] and [[source-stripe-api-reserve-hold-object]] — Reserves and Hold fields.
- [[source-stripe-api-reserve-release-create]] and [[source-stripe-api-reserve-release-object]] — separate Reserve Release operation and resource.

## Raw Sources

- [[raw/stripe-api-reserve-hold-update-2026-11-07|Update a ReserveHold, captured 2026-11-07]]
