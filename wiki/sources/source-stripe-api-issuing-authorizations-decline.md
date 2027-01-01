---
title: "Stripe Issuing — Decline an authorization (deprecated)"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/authorizations/decline"
raw_files:
  - "stripe-api-issuing-authorizations-decline-2026-11-07.md"
tags: [stripe, issuing, authorizations, api, webhooks, deprecation]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference marks `POST /v1/issuing/authorizations/{id}/decline` **deprecated**. The legacy operation declines a pending Issuing Authorization within the real-time authorization timeout window. Stripe directs integrations to [decline in the webhook response](https://docs.stripe.com/issuing/controls/real-time-authorizations.md#authorization-handling). The capture does not give the timeout duration or webhook response schema (raw lines 5–15).

- [[source-stripe-issuing-controls-real-time-authorizations]] — November 2026 Stripe guide — Issuing real-time authorizations.

- [[source-stripe-issuing-controls-real-time-authorizations-direct-webhook-migration]] — November 2026 Stripe guide — Migrate to direct webhook response.

## Legacy request and result

The Authorization ID is required. Optional metadata can be cleared by posting an empty value for an individual key or for the entire map. The endpoint returns a declined Authorization (raw lines 157–167).

The `2026-10-28.endive` example shows a non-live response with `approved=false`, `status=closed`, no transactions, and `verification_failed` in request history alongside a CVC mismatch. The fixture does not establish a default reason for declines from this operation or show that the mismatch caused its result (raw lines 9–29, 108–111 and 127–155).

## Related

- [[source-stripe-api-issuing-authorizations-approve]] — separate deprecated approval operation.
- [[source-stripe-api-events-types#Selection and preview scope]] — scope of the synchronous authorization request event.
- [[stripe-issuing#Authorizations and transactions]] — issuer authorization context.

## Raw Sources

- [[raw/stripe-api-issuing-authorizations-decline-2026-11-07|Decline an Issuing Authorization, captured 2026-11-07]]
