---
title: "Stripe — API v1 idempotent requests"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/idempotent_requests"
raw_files:
  - "stripe-api-idempotent-requests-2026-12-29.md"
  - "stripe-error-low-level-2026-11-07.md"
  - "stripe-api-idempotent-requests-2026-11-07.md"
tags: [stripe, api-v1, idempotency, retries, errors]
---

## December 29, 2026 · Idempotent requests

For API v1, retrying a `POST` with the same key and parameters returns the first saved status code and body, including `500` errors. Stripe automatically removes keys after they are at least 24 hours old, and reuse after removal starts a new request.

- The client generates a unique key of up to 255 characters. Avoid sensitive data. All v1 `POST` requests accept keys. Keys have no effect on v1 `GET` or `DELETE` requests.
- Stripe saves v1 results only once endpoint execution begins. Validation failures and concurrent conflicts that prevent execution are retryable without a saved result. Changing parameters for a retained key causes an error. API v2 skips successful operations and retries failed work where possible, returning an updated response or an error.

On 2026-11-07, line 22 described automatic key removal as something the reader could do. On 2026-12-29, line 22 explicitly assigns automatic removal to Stripe. Both captures retain the minimum age of 24 hours and treat reuse after removal as a new request. Neither specifies an exact removal time.

Evidence — [[raw/stripe-api-idempotent-requests-2026-12-29|Idempotent requests, December 29]] · Idempotent requests, lines 7–12 and 14–26, especially line 22 for API v1 key removal.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

## November 2026 Stripe advanced HTTP error handling

The November 7 advanced HTTP guide distinguishes content, network and server errors. Its idempotency and replay instructions apply to API v1. It directs API v2 callers to [[source-stripe-api-v2-overview#Idempotent replay|separate replay behavior and its 30-day window]]. In v1, GET and DELETE do not need keys. The POST instructions below apply to a keyed operation (advanced guide raw lines 9–25 and 76–90).

- **Content errors:** Inspect `code` where present. Once v1 POST execution begins, the keyed result can include an error, such as a cached `400`. Failures before execution, such as invalid parameters, an invalid key or rate limiting in that phase, do not cache a result. Resolve the cause. If `409` indicates the same key is still executing, wait and retry with the same key and parameters. Before changing parameters and using a fresh key, establish that the original request did not succeed and is no longer executing (advanced guide raw lines 27–37).
- **Unknown outcome:** For an ambiguous network failure, reuse the original key and parameters only in the first 24 hours. Retention is at least 24 hours, but using an old key after pruning can start a new request. If still unresolved at 24 hours, stop using either key. Retrieve the resource, check the Dashboard and reconcile with verified webhook events. Contact Stripe Support before repeating the operation if its outcome stays unknown (advanced guide raw lines 39–49, 60–68 and 80–95).
- **Server errors:** A `500` can have side effects. A keyed v1 POST replays a cached `500` while retained. Stripe's incident reconciliation may emit events for created objects without changing the cached response, and may leave some operations unresolved (advanced guide raw lines 58–68).

`Idempotent-Replayed: true` identifies a replay. `Stripe-Should-Retry: true` calls for exponential backoff. A value of `false` says to stop retrying. When absent, use the status and other response information. Automatic retry defaults vary by SDK, version and client construction. Persist an operation's key for retries across SDK calls or process restarts when needed (advanced guide raw lines 45–49 and 88–107).

See [[source-stripe-api-errors#HTTP status and error type|REST error status and type]] and the [[source-stripe-api-errors#November 2026 Stripe API error code catalog|individual error-code catalog]] for their separate scopes.

## Raw Sources

- [[raw/stripe-api-idempotent-requests-2026-12-29|December 29, 2026 · Idempotent requests]]

- [[raw/stripe-error-low-level-2026-11-07|November 2026 capture]]

- [[raw/stripe-api-idempotent-requests-2026-11-07|Idempotent requests, captured 2026-11-07]]
