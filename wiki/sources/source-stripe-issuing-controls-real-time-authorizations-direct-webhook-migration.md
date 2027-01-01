---
title: "Stripe Issuing — Migrate to direct authorization webhook responses"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/controls/real-time-authorizations/direct-webhook-migration"
raw_files:
  - "stripe-issuing-controls-real-time-authorizations-direct-webhook-migration-2026-12-29.md"
  - "stripe-issuing-controls-real-time-authorizations-direct-webhook-migration-2026-11-07.md"
tags: [stripe, issuing, authorizations, webhooks, migration]
---

## December 29, 2026 · Migrate to direct webhook response

Existing Stripe Issuing integrations can replace the deprecated `/approve` or `/decline` call with a decision in the `issuing_authorization.request` webhook response. Stripe still sends `issuing_authorization.created` or `issuing_authorization.updated` after the decision.

- Return HTTP `200` with a specific `Stripe-Version` and matching JSON containing Boolean `approved`. Partial approvals for controllable amounts can include `amount`. Response validation failures produce `request_history.reason=webhook_error` and a detailed `request_history.reason_message`.
- Stripe recommends gradually shifting traffic after sandbox testing. If both methods are used for one request, the API decision takes priority.

On November 7, 2026, both Ruby examples read the payload and then referenced `event` without showing its construction (lines 71–74, 94–97). On December 29, 2026, both examples construct and verify the event and halt with HTTP `400` on JSON parsing or signature verification errors (lines 71–80, 100–109). The direct response requirements and API decision precedence stayed the same (both captures, lines 48–50, 63).

Evidence — [[raw/stripe-issuing-controls-real-time-authorizations-direct-webhook-migration-2026-12-29|Migrate to direct webhook response, December 29]] · Lines 9–17, 34–50, 56–63 and 68–145, including both Ruby handlers under `Migrate to direct response`.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] migration guide applies to existing Issuing integrations that call the deprecated [[source-stripe-api-issuing-authorizations-approve#Overview|Approve]] or [[source-stripe-api-issuing-authorizations-decline#Overview|Decline]] operation during `issuing_authorization.request` processing. The direct flow returns the authorization decision in the webhook response and removes the additional API call. Stripe still sends a subsequent `issuing_authorization.created` or `issuing_authorization.updated` event. The guide routes new integrations to [[source-stripe-issuing-controls-real-time-authorizations|direct real-time authorization responses]]. See [[stripe-issuing#Authorizations and transactions]] for the broader event and resource flow (raw lines 5–17, 32–36).

## Response and validation

Return HTTP 200 with a specific `Stripe-Version` header and a Boolean `approved` in a JSON body compatible with that version. For controllable-amount authorizations, the guide permits optional `amount` for a partial approval. The `2023-08-16` version appears in the Ruby migration example (raw lines 38–50, 96–115).

When response validation fails, the guide records `request_history.reason=webhook_error` and a detailed `request_history.reason_message`. See [[source-stripe-api-issuing-authorizations-object#Pending request and verification history|Authorization readback]] for the object context and the separate [[source-stripe-issuing-controls-real-time-authorizations#Monitoring and two public-preview fallbacks|real-time authorization guide]] for timeout and fallback behavior (migration guide raw lines 52–57).

## Migration precedence

The guide recommends sandbox testing followed by a gradual shift from legacy endpoint calls to direct responses. **If an integration uses both the legacy method and a direct response for the same request, the API method’s decision takes precedence.** The Ruby example branches by authorization and inspects the later event’s request history. It illustrates migration behavior within the capture’s scope (raw lines 59–65, 88–134).

## Raw Sources

- [[raw/stripe-issuing-controls-real-time-authorizations-direct-webhook-migration-2026-12-29|December 29, 2026 · Migrate to direct webhook response]]

- [[raw/stripe-issuing-controls-real-time-authorizations-direct-webhook-migration-2026-11-07|November 7, 2026 capture]]
