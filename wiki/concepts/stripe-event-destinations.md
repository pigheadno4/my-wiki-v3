---
title: "Stripe Event Destinations"
type: concept
category: technology
tags: [stripe, event-destinations, webhooks, api-v2]
---

## Overview

Stripe Event Destinations support thin and snapshot events. The [[source-stripe-api-v2-core-event-destinations|Core Event Destinations API family]] identifies webhook, Amazon EventBridge and Azure Event Grid transports and maps the separate create, update, retrieve, list, delete, disable and enable operations.

- [[raw/stripe-event-destinations-overview-2026-11-07]] — Overview navigation for Stripe event destinations.

## Destinations and delivery

- The [[source-stripe-api-v2-core-event-destinations-object#Transport and delivery status|Core Event Destination Object]] describes delivery attempts to enabled destinations with active provider configuration. Disabled destinations receive no attempts. Transport and snapshot rendering version are fixed at creation.

- [[source-stripe-event-destinations-eventbridge#November 2026 Stripe Amazon EventBridge destination]] — November 2026 AWS source association, delivery and replay limits, event versions and response-dependent restrictions.
- [[source-stripe-event-destinations-eventgrid#November 2026 Stripe Azure Event Grid destination]] — November 2026 Azure partner authorization, topic activation, Azure handler and Stripe delivery scope.
- [[source-stripe-events-how-events-work#November 2026 how Stripe events work]] — November 2026 thin and snapshot payloads, permissions, retention, retries and missing-event recovery.
- [[source-stripe-events-set-up-events#November 2026 setting up Stripe event destinations]] — November 2026 webhook event format, signature checking, local testing and live setup.

## Lifecycle operations

- [[source-stripe-api-v2-core-event-destinations-create#Request the signing secret at creation|Create a Core Event Destination]] documents the public API signing-secret selector at creation and says public clients cannot retrieve it later. The URL has a separate selector.
- [[source-stripe-api-v2-core-event-destinations-list|List Core Event Destinations]] documents token paging and the URL selector and records why the null URLs in the List and Retrieve fixtures remain unresolved.
- [[source-stripe-api-v2-core-event-destinations-update|Update a Core Event Destination]] documents changes to enabled event types and the webhook target, with separate URL response inclusion.

- [[raw/stripe-api-v2-core-event-destinations-delete-2026-11-07]] — Event Destinations Delete reference.

- [[raw/stripe-api-v2-core-event-destinations-disable-2026-11-07]] — Event Destinations Disable reference.

- [[raw/stripe-api-v2-core-event-destinations-enable-2026-11-07]] — Event Destinations Enable reference.

- [[raw/stripe-api-v2-core-event-destinations-retrieve-2026-11-07]] — Event Destinations Retrieve reference.

## Testing and events

- The [[source-stripe-api-v2-core-event-destinations-event-types|Event Destination thin event catalog]] identifies `v2.core.event_destination.ping` as a connection test.

The documented ping operation sends a test event to a destination and returns an Event object. The Endive example returns `v2.core.event_destination.ping` and uses conflicting request and destination IDs, so see the fixture qualification in [[source-stripe-api-v2-core-events-ping#Send a destination ping]].

- [[source-stripe-api-v2-core-events-event-types#November 2025 preview event generation failure alert|November 2025 preview event generation failure alert]] — The dated thin event reports resolution after a generation failure and documents the private-to-public preview payload changes.

- [[source-stripe-connect-accounts-v2-migrate-integration#November 2026 Connect integration migration to Accounts v2]] — Dated Connect integration migration, interoperability and event testing paths.

- [[source-stripe-events-manage-webhook-endpoints#November 2026 managing Stripe webhook endpoints]] — November 2026 delivery recovery, signature debugging and public-preview event generation alerts and thin handlers.

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-12-16-create-disabled-event-destinations#December 29, 2026 · Adds support for creating disabled event destinations|Adds support for creating disabled event destinations]] — Stripe API v2 `2026-12-16.endive` release note on creating disabled event destinations, the enabled default and upgrade steps.

- [[source-stripe-api-events-types#December 29, 2026 · Types of events|Types of events]] — Stripe API v1 snapshot event reference for selecting webhook event types and distinguishing Terminal asset review, reader actions and deployment outcomes.

- [[source-stripe-api-events-list#December 29, 2026 · List all events|List all events]] — Stripe API v1 List all events reference covering account scope, snapshot versions and webhook delivery filters.
- [[source-stripe-api-events-object#December 29, 2026 · The Event object|The Event object]] — Stripe v1 Event object reference covering snapshot versions, account and fetch context, non-live mode and webhook delivery counts for endpoints belonging to Connect platforms or apps with account access.

- [[source-stripe-events-set-up-events#December 29, 2026 · Set up events|Set up events]] — December 2026 guide to choosing thin or snapshot webhook events, verifying requests, testing with the Stripe CLI and configuring a live Workbench destination.
- [[source-stripe-api-v2-core-event-destinations-create#December 29, 2026 · Create an Event Destination|Create an Event Destination]] — Stripe API v2 Create an Event Destination reference covering initial delivery status, subscription scope and webhook signing-secret access at creation.

- [[source-stripe-event-destinations-eventbridge#December 29, 2026 · Send events to Amazon EventBridge|Send events to Amazon EventBridge]] — Stripe Amazon EventBridge guide for partner source association, CloudWatch delivery checks, replay and response limits.
- [[source-stripe-event-destinations-eventgrid#December 29, 2026 · Send events to Azure Event Grid|Send events to Azure Event Grid]] — Stripe Azure Event Grid setup guide covering partner authorization, topic activation, handler routing and response limits
