---
title: "Stripe — Create a Reserve Plan"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reserve/plan/create"
raw_files:
  - "stripe-api-reserve-plan-create-2026-11-07.md"
tags: [stripe, api-v1, connect, reserves, reserve-plans]
---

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

- [[raw/stripe-api-reserve-plan-create-2026-11-07|Create a ReservePlan, captured 2026-11-07]]
