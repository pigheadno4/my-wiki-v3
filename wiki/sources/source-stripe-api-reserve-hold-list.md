---
title: "Stripe — List Reserve Holds"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reserve/hold/list"
raw_files:
  - "stripe-api-reserve-hold-list-2026-12-29.md"
  - "stripe-api-reserve-hold-list-2026-11-07.md"
tags: [stripe, api-v1, connect, reserves, pagination]
---

## December 29, 2026 · List ReserveHolds

`GET /v1/reserve/holds` lists ReserveHolds on your own account or one of your connected accounts, newest first. The connected-account example uses the `Stripe-Account` header.

- Filter by `reserve_plan`, `reserve_release`, `source_charge`, a supported lowercase three-letter ISO `currency` code or releasability. The description of `is_releasable` does not specify what explicit `false` returns.
- Use `starting_after` for the next page or `ending_before` for the previous page. `limit` accepts 1–100 and defaults to 10. An empty `data` array means no more holds are available.

On 2026-11-07, the description referred to previously created holds and the example showed a connected account (lines 7–15). On 2026-12-29, the description explicitly covers your own account or one connected account, and the example uses `2026-12-16.endive` instead of `2026-10-28.endive` (lines 7–15). Ordering, response examples, parameters and return semantics are unchanged across both captures (lines 7, 18–98).

Evidence — [[raw/stripe-api-reserve-hold-list-2026-12-29|List ReserveHolds, December 29]] · List ReserveHolds and Request, lines 5–15. Parameters and Returns, lines 70–98.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `GET /v1/reserve/holds` lists Reserve Holds newest first. Use `reserve_plan`, `reserve_release`, or `source_charge` with the appropriate ID to trace holds tied to those resources. The optional `currency` filter accepts a supported lowercase currency. The `is_releasable` description documents selecting releasable holds and leaves the meaning of an explicit `false` unstated (lines 5–7 and 70–91).

## Response and account scope

Use `starting_after` and `ending_before` to page through the `data` array. `limit` ranges from 1 to 100 and defaults to 10. The array is empty when no holds remain (lines 75–98).

The `2026-10-28.endive` example sends a connected-account `Stripe-Account` header. Its non-live results include a standalone hold without Plan or Charge IDs and a charge-backed hold with both IDs. The example leaves general eligibility and the effects of supplying multiple filters unspecified (lines 11–68).

## Related Pages

- [[stripe-reserves]] and [[source-stripe-api-reserves]] — Stripe Reserves concepts and API routes.
- [[source-stripe-api-reserve-hold-object]], [[source-stripe-api-reserve-plan-object]], and [[source-stripe-api-reserve-release-object]] — related objects.

## Raw Sources

- [[raw/stripe-api-reserve-hold-list-2026-12-29|December 29, 2026 · List ReserveHolds]]

- [[raw/stripe-api-reserve-hold-list-2026-11-07|List ReserveHolds, captured 2026-11-07]]
