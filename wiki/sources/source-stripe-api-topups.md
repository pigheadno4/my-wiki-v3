---
title: "November 2026 Balance Top-ups API Family"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/topups"
raw_files:
  - "stripe-api-topups-2026-11-07.md"
tags: [stripe, stripe-balance, top-ups, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] Top-ups reference describes creating a Top-up to add funds to the Stripe balance. A Top-up has a unique, random ID and can be retrieved individually or listed (raw line 46).

## Operations and events

The family maps Create, Update, Retrieve, List and Cancel under `/v1/topups`. These links route to the individual operation references (raw lines 7–27).

- [[raw/stripe-api-topups-list-2026-11-07]] — List Top-ups with optional status filtering and v1 cursors.

- [[raw/stripe-api-topups-retrieve-2026-11-07]] — Retrieve a Top-up by ID.

| Event | Documented trigger |
| --- | --- |
| `topup.created` | A top-up is created |
| `topup.succeeded` | A top-up succeeds |
| `topup.failed` | A top-up fails |
| `topup.canceled` | A top-up is canceled |
| `topup.reversed` | A top-up is reversed |

The event descriptions give trigger meanings. The capture leaves delivery order and timing, settlement timing, and exact operation prerequisites unspecified (raw lines 29–48).

## Related Pages

- [[stripe-topups]] — Top-up operations, state and reconciliation.
- [[source-stripe-api-topups-create]], [[source-stripe-api-topups-update]] and [[source-stripe-api-topups-cancel]] — operation-specific inputs and effects.
- [[source-stripe-api-topups-object]] — Top-up status and associated balance transaction.
- [[source-stripe-api-balance]] — separate current Stripe balance read.
- [[source-stripe-api-events-types]] — public v1 snapshot event taxonomy.

## Raw Sources

- [[raw/stripe-api-topups-2026-11-07|Balance Top-ups API family, captured 2026-11-07]]
