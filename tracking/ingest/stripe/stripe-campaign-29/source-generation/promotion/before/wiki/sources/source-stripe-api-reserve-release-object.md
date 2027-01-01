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

- [[raw/stripe-api-reserve-release-2026-11-07]] — Reserve Releases endpoint and event map.

- [[raw/stripe-api-reserve-release-list-2026-11-07]] — List Reserve Releases by currency, Hold or Plan. Example request and response parent IDs differ.

- [[raw/stripe-api-reserve-release-update-2026-11-07]] — Update metadata on an existing Reserve Release.

- [[raw/stripe-api-reserve-release-retrieve-2026-11-07]] — Retrieve a Reserve Release by ID. Amounts use the documented currency minor unit.

## Raw Sources

- [[raw/stripe-api-reserve-release-object-2026-11-07|The ReserveRelease object, captured 2026-11-07]]
