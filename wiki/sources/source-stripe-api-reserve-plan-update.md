---
title: "Stripe — Update a Reserve Plan"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reserve/plan/update"
raw_files:
  - "stripe-api-reserve-plan-update-2026-12-29.md"
  - "stripe-api-reserve-plan-update-2026-11-07.md"
tags: [stripe, api-v1, connect, reserves, reserve-plans]
---

## December 29, 2026 · Update a ReservePlan

`POST /v1/reserve/plans/{id}` updates a ReservePlan’s configuration, percentage or metadata and returns the updated object. Callers must supply the plan ID and cannot update plans created by Stripe.

- Optional `percent` specifies the integer percentage of each Charge to reserve. `fixed_release` sets when all funds release for a fixed plan, while `rolling_release` sets the holding period for a rolling plan.
- Post an empty value to a metadata key to remove it or to `metadata` to clear all keys.

The 2026-11-07 description did not state a creator restriction (line 7). The 2026-12-29 description explicitly excludes Stripe-created plans (line 7). The parameters and return contract are unchanged (both captures, lines 46–65). The example API version changed from `2026-10-28.endive` to `2026-12-16.endive` (line 14 in each capture).

Evidence — [[raw/stripe-api-reserve-plan-update-2026-12-29|Update a ReservePlan, December 29]] · Lines 5–7 cover update eligibility, lines 11–44 show the connected-account example, and lines 46–65 describe parameters and the return value.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/reserve/plans/{id}` takes a required Reserve Plan ID and returns the updated Plan. Optional inputs include the integer `percent` of each Charge to reserve and `metadata`. The `fixed_release` input configures when all funds release for a fixed plan. The `rolling_release` input configures how long a rolling plan holds reserves. Send empty metadata values to clear one key or the whole map (lines 5–7 and 46–65).

## Example scope

The non-live `2026-10-28.endive` example uses a connected-account `Stripe-Account` header. It updates a rolling USD plan and shows 20 percent, 40 days after charge, and the submitted metadata. The request sends `rolling_release[expires_on]=1755997558`, while the response shows `expires_on: 1755997675`. The capture leaves that difference, plan-type conversion, and effects on already-held funds unspecified (lines 11–44).

## Related Pages

- [[stripe-reserves]] and [[source-stripe-api-reserve-plan]] — Reserve Plan lifecycle and API routes.
- [[source-stripe-api-reserve-plan-object]] — Plan types, state, and destination fields.
- [[source-stripe-radar-for-platforms]] — platform Dashboard reserve actions.

## Raw Sources

- [[raw/stripe-api-reserve-plan-update-2026-12-29|December 29, 2026 · Update a ReservePlan]]

- [[raw/stripe-api-reserve-plan-update-2026-11-07|Update a ReservePlan, captured 2026-11-07]]
