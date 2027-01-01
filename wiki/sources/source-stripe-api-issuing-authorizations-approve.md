---
title: "Stripe Issuing — Approve an authorization (deprecated)"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/authorizations/approve"
raw_files:
  - "stripe-api-issuing-authorizations-approve-2026-12-29.md"
  - "stripe-api-issuing-authorizations-approve-2026-11-07.md"
tags: [stripe, issuing, authorizations, api, webhooks, deprecation]
---

## December 29, 2026 · Approve an authorization

The deprecated `POST /v1/issuing/authorizations/{id}/approve` approves a pending Issuing `Authorization`. Stripe directs callers to approve directly in the real-time authorization webhook response.

- Make the legacy request within the real-time authorization timeout window using the required Authorization ID.
- When `pending_request.is_amount_controllable` is `true`, supply a positive integer `amount` to approve less than `pending_request.amount`. For a higher value, Stripe approves the requested amount except for fuel dispenser status checks. Use `decline` to decline.

On 2026-11-07, the `amount` description allowed callers to control the hold without specifying how Stripe handled higher values (lines 151–152). On 2026-12-29, it explicitly describes lower approvals and says higher values result in approval of the requested amount except for fuel dispenser status checks (lines 151–152). The example `Stripe-Version` changed from `2026-10-28.endive` to `2026-12-16.endive` (line 14 in each capture). These edits do not establish a rollout date.

Evidence — [[raw/stripe-api-issuing-authorizations-approve-2026-12-29|Approve an authorization, December 29]] · 2026-12-29 lines 5–15, 146–159, especially Parameters line 152.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-api-issuing-authorizations-approve-2026-12-29|December 29, 2026 · Approve an authorization]]

- [[raw/stripe-api-issuing-authorizations-approve-2026-11-07|Approve an Issuing Authorization, captured 2026-11-07]]
