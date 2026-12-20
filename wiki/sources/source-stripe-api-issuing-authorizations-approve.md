---
title: "Stripe Issuing — Approve an authorization (deprecated)"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/authorizations/approve"
raw_files:
  - "stripe-api-issuing-authorizations-approve-2026-11-07.md"
tags: [stripe, issuing, authorizations, api, webhooks, deprecation]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference marks `POST /v1/issuing/authorizations/{id}/approve` **deprecated**. The legacy operation approves a pending Issuing Authorization within the real-time authorization timeout window. Stripe directs integrations to [approve in the webhook response](https://docs.stripe.com/issuing/controls/real-time-authorizations.md#authorization-handling). See [[source-stripe-api-events-types#Selection and preview scope]] for the separate synchronous request event and selection requirement (Approve raw lines 5–15).

- [[source-stripe-issuing-controls-real-time-authorizations]] — November 2026 Stripe guide — Issuing real-time authorizations.

- [[source-stripe-issuing-controls-real-time-authorizations-direct-webhook-migration]] — November 2026 Stripe guide — Migrate to direct webhook response.

## Legacy request and result

The Authorization ID is required. Supply a positive `amount` to override the hold only when `pending_request.is_amount_controllable=true`. The parameter description directs callers to the distinct [[source-stripe-api-issuing-authorizations-decline|Decline operation]] for decline. Optional metadata supports clearing individual keys or the entire map using empty values. The endpoint returns an approved Authorization (Approve raw lines 146–159).

> [!warning] Response example and object scope
> The `2026-10-28.endive` request example returns `approved=true` with `status=pending` and no transactions in test mode. The [[source-stripe-api-issuing-authorizations-object|Authorization object reference]] allows a pending authorization to be awaiting a decision or, if approved, awaiting capture. Its field description says `pending_request` is non-null only during the request webhook, although the legacy approval example also shows it populated with amount control disabled. Keep the example scoped to this fixture. It does not establish REST field availability or a completed capture (Approve raw lines 11–29 and 105–135, Authorization object capture lines 233–249).

## Related

- [[stripe-issuing#Authorizations and transactions]] — issuer authorization and transaction context.
- [[source-stripe-radar-issuing]] — separate issuer-side risk evaluation.

## Raw Sources

- [[raw/stripe-api-issuing-authorizations-approve-2026-11-07|Approve an Issuing Authorization, captured 2026-11-07]]
