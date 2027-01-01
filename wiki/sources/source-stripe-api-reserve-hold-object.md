---
title: "Stripe — The Reserve Hold object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reserve/hold/object"
raw_files:
  - "stripe-api-reserve-hold-object-2026-12-29.md"
  - "stripe-api-reserve-hold-object-2026-11-07.md"
tags: [stripe, api-v1, connect, reserves, reserve-holds]
---

## December 29, 2026 · The ReserveHold object

A `reserve.hold` with `reason=charge` is created automatically on pay-in under an active Reserve Plan. `reason=standalone` indicates no associated Charge and does not establish how the Hold was created.

- Use `created_by` to distinguish creation by an application from creation by Stripe. `livemode=false` includes sandbox objects.
- `is_releasable=false` can occur during release and does not confirm completion. Request `release_details` with `expand` to see the Releases and amounts for the Hold.

On 2026-11-07, `livemode=false` was described for test mode and `standalone` specified creation by API call without an associated Charge (lines 76–77 and 88–89). On 2026-12-29, `false` covers all non-live objects, including sandbox objects, and `standalone` specifies only the absence of an associated Charge (lines 76–77 and 88–89).

Evidence — [[raw/stripe-api-reserve-hold-object-2026-12-29|The ReserveHold object, December 29]] · Attributes, lines 49–56, 73–77 and 82–92

Related — [[stripe]] · [[stripe-reserves]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. A Reserve Hold with `reason=charge` is automatically created on pay-in under an active Reserve Plan. A `standalone` Hold is created by an API call without an associated Charge. `reserve_plan` and `source_charge` are separately nullable and expandable (lines 82–101). See [[stripe-reserves|Stripe Reserves]].

## Balance and release fields

- `amount` is a positive integer in the smallest currency unit. The capture describes nullable `amount_releasable` in cents. It does not explain how that wording applies to currencies with other units (lines 40–44).
- `destination` is the reserve balance receiving the funds: `other`, `risk_reserved`, or `settlement_reserved`. `source_type` describes the source balance and is `bank_account`, `card`, or `fpx` (lines 61–71 and 103–108).
- Nullable `is_releasable` can be false while release is still in progress, so it cannot establish complete release. Nullable `release_details` lists Releases and their amounts for this Hold. That field is omitted by default and can be included with `expand`. The object separately exposes `release_schedule` (lines 73–74 and 91–95).

The non-live example shows a standalone card Hold with null Plan and Charge references, two different release timestamps, and no `destination` field. The example gives no default destination or schedule calculation (lines 9–30).

- [[raw/stripe-changelog-dahlia-2026-06-24-reserve-hold-reserve-release-details-2026-11-07]] — 2026-06-24.dahlia reference. Dated Reserve Hold release details.

- [[source-stripe-api-reserve-plan-object#September 2026 Endive settlement reserves]] — 2026-09-30.endive reference. Dated settlement Reserve Plan, Hold and Release resource changes.

## Related Pages

- [[source-stripe-api-reserves]] — Reserves API overview.
- [[source-stripe-api-reserve-hold-create]], [[source-stripe-api-reserve-hold-list]], and [[source-stripe-api-reserve-hold-update]] — Hold operations.
- [[source-stripe-api-reserve-plan-object]] and [[source-stripe-api-reserve-release-object]] — related Reserve Plan and Release objects.

- [[raw/stripe-api-reserve-hold-retrieve-2026-11-07]] — Retrieve an existing Reserve Hold by ID.

## Raw Sources

- [[raw/stripe-api-reserve-hold-object-2026-12-29|December 29, 2026 · The ReserveHold object]]

- [[raw/stripe-api-reserve-hold-object-2026-11-07|The ReserveHold object, captured 2026-11-07]]
