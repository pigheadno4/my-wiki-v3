---
title: "Stripe — Create a Reserve Release"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reserve/release/create"
raw_files:
  - "stripe-api-reserve-release-create-2026-11-07.md"
tags: [stripe, api-v1, connect, reserves, reserve-releases]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/reserve/releases` manually releases funds from a Hold and returns a Reserve Release. Pass the required `reserve_hold` ID. An optional `amount` is a positive integer in the smallest currency unit. Omitting it releases the Hold’s full **releasable** amount. Optional inputs include a supported lowercase `currency` and `metadata` (lines 5–7 and 40–56).

## Example scope

The `2026-10-28.endive` example sends a connected-account `Stripe-Account` header and an explicit amount of 500 in USD’s smallest unit. Its non-live Release shows the same amount, the Hold ID, `reason: hold_released_early`, a populated `released_at`, and a null Plan (lines 11–38). The example illustrates an explicit-amount release. See the Hold object for releasability and in-progress release fields.

## Related Pages

- [[stripe-reserves]] and [[source-stripe-api-reserves]] — Stripe Reserves and API overview.
- [[source-stripe-api-reserve-hold-object]] and [[source-stripe-api-reserve-release-object]] — Hold and Release fields.
- [[source-stripe-api-balance]] — balance context.

## Raw Sources

- [[raw/stripe-api-reserve-release-create-2026-11-07|Create a ReserveRelease, captured 2026-11-07]]
