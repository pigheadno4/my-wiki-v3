---
title: "Stripe — Snapshot Events API overview"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/events"
raw_files:
  - "stripe-api-events-2026-11-07.md"
tags: [stripe, api-v1, events, webhooks, connect, snapshot-events]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes snapshot Events on the v1 API. When another API resource changes, Stripe creates an Event containing information about the action and the affected resource. The page illustrates a successful payment with `charge.succeeded` and its Charge in event data. It also uses subscription creation to illustrate that a single action can generate multiple events (raw lines 15–17).

## Delivery and retrieval

Configure an event destination to listen for activity your integration needs to handle. Connect platforms can receive notifications for activity on their connected accounts. The connected-account event has an `account` attribute identifying the relevant account (raw lines 19–21).

The overview maps `GET /v1/events/{id}` and `GET /v1/events`. It gives a 30-day window for retrieving an individual Event, which the separate [[source-stripe-api-events-retrieve|Retrieve Event reference]] measures from creation (overview raw lines 7–15 and 23, Retrieve Event capture line 7). See the [[source-stripe-api-events-list|List Events reference]] for the list endpoint's own scope. Direct retrieval, event delivery and storage are separate concerns. This capture covers snapshot Events and supplies no thin payload, delivery-order or replay contract.

## Related

- [[source-stripe-api-tour#Key Objects]] — Event's role among Stripe API objects.
- [[source-stripe-api-versions#Request and event versions]] — API version context for retrieving and delivering events.
- [[source-stripe-api-events-object]] — Event object fields.
- [[source-stripe-api-events-types]] — dated v1 snapshot event names and triggers.
- [[stripe-subscriptions#Key Webhook Events]] — application-level subscription event handling.

- [[raw/stripe-api-webhook-endpoints-2026-11-07]] — v1 Webhook Endpoints API family and exact operation map.

- [[source-stripe-api-v2-core-events]] — Separate Core Events v2 retrieval, public thin event catalogue, and ping routes.

- [[raw/stripe-api-webhook-endpoints-retrieve-2026-11-07]] — Retrieve a v1 Webhook Endpoint by its ID.

## Raw Sources

- [[raw/stripe-api-events-2026-11-07|Events overview, captured 2026-11-07]]
