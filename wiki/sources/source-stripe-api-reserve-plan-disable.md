---
title: "Stripe — Disable a Reserve Plan"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reserve/plan/disable"
raw_files:
  - "stripe-api-reserve-plan-disable-2026-11-07.md"
tags: [stripe, api-v1, connect, reserves, reserve-plans]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/reserve/plans/{id}/disable` uses a required Reserve Plan ID and returns the updated Plan. The prose describes a transition to `disabled`, asynchronous release of all associated Reserve Holds, and an irreversible action. A disabled Plan cannot be re-enabled (lines 5–11 and 44–51).

## Example scope

The non-live `2026-10-28.endive` example uses a connected-account `Stripe-Account` header and shows `status: disabling` with `disabled_at: null`. This illustrates an intermediate response. The capture gives no time by which the final status or all associated releases will be recorded (lines 15–42).

## Related Pages

- [[stripe-reserves]] and [[source-stripe-api-reserve-plan]] — reserve lifecycle and Plan operations.
- [[source-stripe-api-reserve-plan-object]], [[source-stripe-api-reserve-hold-object]], and [[source-stripe-api-reserve-release-object]] — related status, holds, and releases.

## Raw Sources

- [[raw/stripe-api-reserve-plan-disable-2026-11-07|Disable a ReservePlan, captured 2026-11-07]]
