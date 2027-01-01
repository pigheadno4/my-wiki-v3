---
title: "Stripe — Update a Reserve Plan"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reserve/plan/update"
raw_files:
  - "stripe-api-reserve-plan-update-2026-11-07.md"
tags: [stripe, api-v1, connect, reserves, reserve-plans]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/reserve/plans/{id}` takes a required Reserve Plan ID and returns the updated Plan. Optional inputs include the integer `percent` of each Charge to reserve and `metadata`. The `fixed_release` input configures when all funds release for a fixed plan. The `rolling_release` input configures how long a rolling plan holds reserves. Send empty metadata values to clear one key or the whole map (lines 5–7 and 46–65).

## Example scope

The non-live `2026-10-28.endive` example uses a connected-account `Stripe-Account` header. It updates a rolling USD plan and shows 20 percent, 40 days after charge, and the submitted metadata. The request sends `rolling_release[expires_on]=1755997558`, while the response shows `expires_on: 1755997675`. The capture leaves that difference, plan-type conversion, and effects on already-held funds unspecified (lines 11–44).

## Related Pages

- [[stripe-reserves]] and [[source-stripe-api-reserve-plan]] — Reserve Plan lifecycle and API routes.
- [[source-stripe-api-reserve-plan-object]] — Plan types, state, and destination fields.
- [[source-stripe-radar-for-platforms]] — platform Dashboard reserve actions.

## Raw Sources

- [[raw/stripe-api-reserve-plan-update-2026-11-07|Update a ReservePlan, captured 2026-11-07]]
