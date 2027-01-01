---
title: "Stripe — Disable a Reserve Plan"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reserve/plan/disable"
raw_files:
  - "stripe-api-reserve-plan-disable-2026-12-29.md"
  - "stripe-api-reserve-plan-disable-2026-11-07.md"
tags: [stripe, api-v1, connect, reserves, reserve-plans]
---

## December 29, 2026 · Disable a ReservePlan

`POST /v1/reserve/plans/{id}/disable` permanently disables a `ReservePlan` and releases all associated `ReserveHolds` asynchronously. Callers cannot disable plans created by Stripe.

Supply the required string `id` and check who created the plan before calling. The updated plan can show `disabling` with `disabled_at` still null, as in the non-live connected-account example.

> [!warning] Contradiction
> The December 29 Connect guide describes immediate release of associated holds. This API reference says release is asynchronous and gives no completion deadline.

The 2026-11-07 reference did not state a creator restriction (lines 5–13). The 2026-12-29 reference explicitly excludes Stripe-created plans (lines 5–15). The required `id` and updated `ReservePlan` return remain unchanged (2026-11-07 lines 44–51, 2026-12-29 lines 46–53).

Evidence — [[raw/stripe-api-reserve-plan-disable-2026-12-29|Disable a ReservePlan, December 29]] · Lines 7–13 for permanent disablement, asynchronous release and the creator restriction, lines 15–44 for the request and response example, and lines 46–53 for Parameters and Returns.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/reserve/plans/{id}/disable` uses a required Reserve Plan ID and returns the updated Plan. The prose describes a transition to `disabled`, asynchronous release of all associated Reserve Holds, and an irreversible action. A disabled Plan cannot be re-enabled (lines 5–11 and 44–51).

## Example scope

The non-live `2026-10-28.endive` example uses a connected-account `Stripe-Account` header and shows `status: disabling` with `disabled_at: null`. This illustrates an intermediate response. The capture gives no time by which the final status or all associated releases will be recorded (lines 15–42).

## Related Pages

- [[stripe-reserves]] and [[source-stripe-api-reserve-plan]] — reserve lifecycle and Plan operations.
- [[source-stripe-api-reserve-plan-object]], [[source-stripe-api-reserve-hold-object]], and [[source-stripe-api-reserve-release-object]] — related status, holds, and releases.

## Raw Sources

- [[raw/stripe-api-reserve-plan-disable-2026-12-29|December 29, 2026 · Disable a ReservePlan]]

- [[raw/stripe-api-reserve-plan-disable-2026-11-07|Disable a ReservePlan, captured 2026-11-07]]
