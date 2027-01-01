---
title: "Stripe — The Reserve Plan object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reserve/plan/object"
raw_files:
  - "stripe-api-reserve-plan-object-2026-12-29.md"
  - "stripe-changelog-endive-2026-09-30-settlement-reserve-api-2026-11-07.md"
  - "stripe-api-reserve-plan-object-2026-11-07.md"
tags: [stripe, api-v1, connect, reserves, reserve-plans]
---

## December 29, 2026 · The ReservePlan object

An `active` ReservePlan can pause collection when its destination balance reaches or exceeds `collection_threshold`. Collection resumes when the balance falls below the threshold, without a change in plan status.

- Stripe compares the destination balance in the plan’s currency against the threshold in that currency’s smallest unit. The field is omitted when unset. Collection may briefly exceed the threshold while the status update propagates.
- `livemode` is `true` only for live objects and `false` otherwise, including sandbox objects.

On 2026-11-07, the object listed no `collection_threshold`, described `active` as reserving funds and associated `livemode` false with test mode (lines 31–38, 70–71 and 85–89). On 2026-12-29, it documents threshold-based pauses and resumption while `active`, possible temporary overcollection and explicit sandbox coverage for `livemode` false (lines 37–38, 73–74 and 88–92).

Evidence — [[raw/stripe-api-reserve-plan-object-2026-12-29|The ReservePlan object, December 29]] · Attributes, lines 37–38, 52–65, 73–74 and 82–92

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. A Reserve Plan applies a percentage to each Charge and affects Charges only while `active`. An unset `currency` means all currencies. The `destination` enum identifies where reserved funds are held (`risk_reserved`, `settlement_reserved`, or `other`) (lines 49–62 and 79–89). See [[stripe-reserves|Stripe Reserves]].

## Status and release type

The object lists `active`, `disabled`, `expired`, and `other`. Its `disabled` and `expired` definitions both say the Plan no longer reserves funds and associated funds have been released. `disabled_at` is nullable (lines 64–65 and 85–98). The separate [[source-stripe-api-reserve-plan-disable|2026-11-07 Disable operation]] shows `disabling` and `disabled_at: null` in its non-live example (Disable lines 24–42). This object enum does not list `disabling`.

The object’s type enum includes `fixed_release`, `rolling_release`, `manual_release`, and `other`. In this object reference, manual release occurs when the Plan is manually disabled. The [`fixed_release`](https://docs.stripe.com/api/reserve/plan/object.md?query=fixed_release) and [`rolling_release`](https://docs.stripe.com/api/reserve/plan/object.md?query=rolling_release) objects describe the all-funds release time and rolling hold duration, respectively (lines 67–74, 82–83 and 100–113).

The non-live object illustration shows an active rolling USD Plan. It leaves `disabled_at` null and omits `destination` (lines 9–27).

### September 2026 Endive settlement reserves

The September 30, 2026 Endive release adds a returned `destination` to all three Reserve objects. Plans and [[source-stripe-api-reserve-hold-object#Balance and release fields|Holds]] list `risk_reserved`, `settlement_reserved`, and `other`. [[source-stripe-api-reserve-release-object#Overview|Releases]] list `payments` and `other`. The former implicit destinations were `risk_reserved` for Plans and Holds and `payments` for Releases. Read each object’s `destination` when reporting or reconciling funds (changelog raw lines 9–12 and 19–46).

Reserve Plan `type` adds `manual_release` and `other` alongside `fixed_release` and `rolling_release`. The returned `manual_release` property indicates that the Plan reserves funds until disabled and releases them without a schedule. Plan `status` also adds `other` alongside `active`, `disabled`, and `expired`. The REST rows describe returned objects. They leave Create and Update inputs, destination defaults and nullability, account eligibility, disable transition timing, and observed money movement unspecified. Direct REST uses `Stripe-Version: 2026-09-30.endive`. See [[stripe-reserves#Reserve Plan|Reserve Plan]] for related operations (changelog raw lines 14–17, 29–51 and 122–131).

## Related Pages

- [[source-stripe-api-reserve-plan]] — Plan routes and events.
- [[source-stripe-api-reserve-plan-create]] and [[source-stripe-api-reserve-plan-update]] — separate request contracts.
- [[source-stripe-api-balance]] and [[source-stripe-radar-for-platforms]] — balance and platform Dashboard context.

## Raw Sources

- [[raw/stripe-api-reserve-plan-object-2026-12-29|December 29, 2026 · The ReservePlan object]]

- [[raw/stripe-changelog-endive-2026-09-30-settlement-reserve-api-2026-11-07|September 30, 2026 Endive settlement reserves changelog]]
- [[raw/stripe-api-reserve-plan-object-2026-11-07|The ReservePlan object, captured 2026-11-07]]
