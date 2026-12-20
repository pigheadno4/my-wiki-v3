---
title: "Stripe — List Reserve Holds"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reserve/hold/list"
raw_files:
  - "stripe-api-reserve-hold-list-2026-11-07.md"
tags: [stripe, api-v1, connect, reserves, pagination]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `GET /v1/reserve/holds` lists Reserve Holds newest first. Use `reserve_plan`, `reserve_release`, or `source_charge` with the appropriate ID to trace holds tied to those resources. The optional `currency` filter accepts a supported lowercase currency. The `is_releasable` description documents selecting releasable holds and leaves the meaning of an explicit `false` unstated (lines 5–7 and 70–91).

## Response and account scope

Use `starting_after` and `ending_before` to page through the `data` array. `limit` ranges from 1 to 100 and defaults to 10. The array is empty when no holds remain (lines 75–98).

The `2026-10-28.endive` example sends a connected-account `Stripe-Account` header. Its non-live results include a standalone hold without Plan or Charge IDs and a charge-backed hold with both IDs. The example leaves general eligibility and the effects of supplying multiple filters unspecified (lines 11–68).

## Related Pages

- [[stripe-reserves]] and [[source-stripe-api-reserves]] — Stripe Reserves concepts and API routes.
- [[source-stripe-api-reserve-hold-object]], [[source-stripe-api-reserve-plan-object]], and [[source-stripe-api-reserve-release-object]] — related objects.

## Raw Sources

- [[raw/stripe-api-reserve-hold-list-2026-11-07|List ReserveHolds, captured 2026-11-07]]
