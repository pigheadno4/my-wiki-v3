---
title: "Stripe — The Reserve Release object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reserve/release/object"
raw_files:
  - "stripe-api-reserve-release-object-2026-11-07.md"
tags: [stripe, api-v1, connect, reserves, reserve-releases]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. A Reserve Release records a positive amount in the smallest currency unit, a currency, the release time, and the balance destination (`payments` or `other`). It distinguishes automatic scheduled Hold expiry, early manual release, reversal due to a refund or dispute, and release after the associated Plan is disabled (lines 34–56 and 64–80). See [[stripe-reserves|Stripe Reserves]].

## Related Hold, Plan, and transaction

`reserve_hold` and `reserve_plan` are separately nullable and expandable IDs. The reference limits population of `reserve_plan` to Releases created by Plan disable or scheduled Hold expiry. `source_transaction` is a separate nullable field for the transaction that triggered the Release (lines 82–89).

The non-live example illustrates early release, with a Hold ID and a null Plan. The response omits the destination field (lines 9–24).

## Related Pages

- [[source-stripe-api-reserves]] — Reserves API overview.
- [[source-stripe-api-reserve-release-create]] — manual Release.
- [[source-stripe-api-reserve-hold-object]] and [[source-stripe-api-reserve-plan-object]] — linked Hold and Plan fields.
- [[source-stripe-api-reserve-plan-disable]] — Plan-disable operation and asynchronous release.

## Raw Sources

- [[raw/stripe-api-reserve-release-object-2026-11-07|The ReserveRelease object, captured 2026-11-07]]
