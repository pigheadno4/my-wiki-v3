---
title: "Stripe — Create a Reserve Plan"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reserve/plan/create"
raw_files:
  - "stripe-api-reserve-plan-create-2026-12-29.md"
  - "stripe-api-reserve-plan-create-2026-11-07.md"
tags: [stripe, api-v1, connect, reserves, reserve-plans]
---

## December 29, 2026 · Create a ReservePlan

`POST /v1/reserve/plans` creates a ReservePlan on a connected account and returns the plan object. Supply an integer `percent` of each Charge to reserve and a `type` of `fixed_release` or `rolling_release`.

- Supply a supported lowercase three-letter ISO `currency` code to limit the plan to one currency. Omit it to cover all currencies.
- The optional `fixed_release` object specifies when to release all funds. The optional `rolling_release` object specifies how long to hold reserves. The reference does not specify conditional requiredness.

On 2026-11-07, the description referred to a given account. On 2026-12-29, it explicitly identifies a connected account. Both examples already target one through `Stripe-Account` (both captures, lines 7 and 15). The example API version changed from `2026-10-28.endive` to `2026-12-16.endive` (respective lines 14). The documented parameters and return object are unchanged (both captures, lines 45–73).

Evidence — [[raw/stripe-api-reserve-plan-create-2026-12-29|Create a ReservePlan, December 29]] · Lines 7–20 cover account scope and the example request, lines 45–69 cover parameters, and lines 71–73 identify the return object.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/reserve/plans` creates a Reserve Plan for an account. Supply `percent`, an integer percentage of each Charge to reserve, and `type`, either `fixed_release` or `rolling_release`. A supported lowercase `currency` scopes the plan to that currency. Omit it for a plan covering all currencies (lines 5–7 and 45–60).

## Release configuration

The optional `fixed_release` object configures when all funds are released on a fixed-release plan. The optional `rolling_release` object configures how long reserves are held on a rolling-release plan. The reference lists both inputs and leaves their exact conditional requiredness unspecified. Success returns a Reserve Plan object (lines 62–73).

The non-live `2026-10-28.endive` example uses `Stripe-Account` for a connected account, a rolling USD plan, 15 percent, a 30-day hold, and an expiry. These values illustrate a request and active response (lines 11–43).

## Related Pages

- [[stripe-reserves]], [[source-stripe-api-reserve-plan]], and [[source-stripe-api-reserve-plan-object]] — reserve lifecycle and Plan fields.
- [[source-stripe-api-reserve-plan-disable]] — disabling an existing plan.
- [[source-stripe-radar-for-platforms]] — separate platform Dashboard actions.

## Raw Sources

- [[raw/stripe-api-reserve-plan-create-2026-12-29|December 29, 2026 · Create a ReservePlan]]

- [[raw/stripe-api-reserve-plan-create-2026-11-07|Create a ReservePlan, captured 2026-11-07]]
