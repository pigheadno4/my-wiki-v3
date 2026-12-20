---
title: "Stripe — API v1 idempotent requests"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/idempotent_requests"
raw_files:
  - "stripe-api-idempotent-requests-2026-11-07.md"
tags: [stripe, api-v1, idempotency, retries, errors]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes using a stable `Idempotency-Key` on a v1 `POST` so a retry of the same operation can reuse the original result. All v1 `POST` requests accept keys. Sending a key on v1 `GET` or `DELETE` has no effect (raw lines 14–18 and 26).

## When Stripe saves or replays a result

- Once endpoint execution begins, Stripe saves the first status code and body for the key. Repeating the request returns the saved result, including a `500` response (raw lines 18 and 24).
- A validation failure or conflict with another concurrently executing request does not save a result when execution never begins. The reference says those requests can be retried. If incoming parameters differ from the original keyed request, the idempotency layer errors (raw lines 22–24).
- A key can be removed after it is at least 24 hours old. Reusing a pruned key starts a new request. The capture does not guarantee the exact pruning time (raw line 22).

- [[raw/stripe-changelog-2015-09-03-reuse-idempotency-tokens-alter-error-2026-11-07]] — 2015-09-03 historical Stripe API note. Requests that reuse idempotency tokens but alter request parameters now throw an error.

## Key construction and related routes

The client creates a key of up to 255 characters. Stripe suggests a version 4 UUID or another high-entropy string and advises against including sensitive data. The non-live curl fixture illustrates a keyed Customer create (raw lines 7–12 and 20).

The same reference describes v2 retry behavior separately. v2 skips successful operations, retries failed portions where possible, and returns an updated response or an error. See [[source-stripe-api-v2-overview#Idempotent replay]] for the separately dated replay scope (Idempotent requests raw line 18).

- [[source-stripe-api-errors]] — API error categories, including idempotency errors.
- [[stripe-node-sdk#Retry Logic]] — versioned SDK retry and automatic-key behavior.

## Raw Sources

- [[raw/stripe-api-idempotent-requests-2026-11-07|Idempotent requests, captured 2026-11-07]]
