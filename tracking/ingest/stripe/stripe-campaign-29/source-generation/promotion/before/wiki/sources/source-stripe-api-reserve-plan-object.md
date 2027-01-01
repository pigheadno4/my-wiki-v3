---
title: "Stripe — The Reserve Plan object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reserve/plan/object"
raw_files:
  - "stripe-api-reserve-plan-object-2026-11-07.md"
tags: [stripe, api-v1, connect, reserves, reserve-plans]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. A Reserve Plan applies a percentage to each Charge and affects Charges only while `active`. An unset `currency` means all currencies. The `destination` enum identifies where reserved funds are held (`risk_reserved`, `settlement_reserved`, or `other`) (lines 49–62 and 79–89). See [[stripe-reserves|Stripe Reserves]].

## Status and release type

The object lists `active`, `disabled`, `expired`, and `other`. Its `disabled` and `expired` definitions both say the Plan no longer reserves funds and associated funds have been released. `disabled_at` is nullable (lines 64–65 and 85–98). The separate [[source-stripe-api-reserve-plan-disable|2026-11-07 Disable operation]] shows `disabling` and `disabled_at: null` in its non-live example (Disable lines 24–42). This object enum does not list `disabling`.

The object’s type enum includes `fixed_release`, `rolling_release`, `manual_release`, and `other`. In this object reference, manual release occurs when the Plan is manually disabled. The [`fixed_release`](https://docs.stripe.com/api/reserve/plan/object.md?query=fixed_release) and [`rolling_release`](https://docs.stripe.com/api/reserve/plan/object.md?query=rolling_release) objects describe the all-funds release time and rolling hold duration, respectively (lines 67–74, 82–83 and 100–113).

The non-live object illustration shows an active rolling USD Plan. It leaves `disabled_at` null and omits `destination` (lines 9–27).

## Related Pages

- [[source-stripe-api-reserve-plan]] — Plan routes and events.
- [[source-stripe-api-reserve-plan-create]] and [[source-stripe-api-reserve-plan-update]] — separate request contracts.
- [[source-stripe-api-balance]] and [[source-stripe-radar-for-platforms]] — balance and platform Dashboard context.

## Raw Sources

- [[raw/stripe-api-reserve-plan-object-2026-11-07|The ReservePlan object, captured 2026-11-07]]
