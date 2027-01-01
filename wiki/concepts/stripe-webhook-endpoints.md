---
title: "Stripe Webhook Endpoints"
type: concept
category: technology
tags: [stripe, webhook-endpoints, webhooks, api-v1]
---

## Overview

The v1 Webhook Endpoints API manages event delivery URLs and their event subscriptions. The [[source-stripe-api-v2-core-event-destinations|Core v2 Event Destinations API]] has its own destination, payload and delivery model.

- [[source-stripe-events-manage-webhook-endpoints#November 2026 managing Stripe webhook endpoints]] — November 2026 delivery recovery, signature debugging and public-preview event generation alerts and thin handlers.

- [[source-stripe-ips]] — November 2026 network reference for separate inbound webhook source addresses and dated list locators.

## v1 endpoint operations

v1 Webhook Endpoint Delete requires the endpoint ID and returns an object with that ID. The reference gives an already-deleted endpoint as an example that raises an error. See [[source-stripe-api-webhook-endpoints-delete#Delete an existing endpoint]].

v1 Webhook Endpoint Update can edit delivery settings and accepts `disabled=true` to disable the endpoint. The Endive fixture returns a disabled endpoint without showing that parameter in the Update request. See [[source-stripe-api-webhook-endpoints-update#Endive request and disabled response]].

- [[raw/stripe-api-webhook-endpoints-2026-11-07]] — Webhook Endpoints API family and operation map.

- [[raw/stripe-api-webhook-endpoints-list-2026-11-07]] — Webhook Endpoints List reference.

- [[raw/stripe-api-webhook-endpoints-retrieve-2026-11-07]] — Webhook Endpoints Retrieve reference.

## Subscriptions and versions

v1 Webhook Endpoint Create requires `url` and `enabled_events`. `['*']` enables all events except event types that require explicit selection, `connect=true` scopes the endpoint to connected-account events, and an optional endpoint `api_version` governs event generation independently from the Create request header. The create response populates `secret`. See [[source-stripe-api-webhook-endpoints-create]].

The v1 Webhook Endpoint object's event-rendering `api_version` is nullable and immutable after creation. This object reference says its nullable signing `secret` is returned only at creation. See [[source-stripe-api-webhook-endpoints-object#Event version, subscriptions and signing secret]].

- [[source-stripe-api-webhook-endpoints-create#November 2026 legacy Stripe Developers Dashboard webhooks]] — November 2026 legacy v1 Dashboard endpoint limit, API version choices and separate Workbench route.

- [[source-stripe-identity-handle-verification-outcomes#Signed webhooks and live setup]] — Dated Identity guide to signed raw-body event handling and the two outcome subscriptions.

- [[source-stripe-identity-handle-verification-outcomes#Verification events and result handling]] — Stripe Identity result, retry, signed-webhook and fulfillment guidance.

## December 2026 documentation

- [[source-stripe-events-manage-webhook-endpoints#December 29, 2026 · Manage webhook endpoints|Manage webhook endpoints]] — December 2026 Stripe webhook guide to delivery recovery, signature verification, destination permissions, secret rotation and thin-event handlers.
