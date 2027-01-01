---
title: "Stripe Thin Events"
type: concept
category: technology
tags: [stripe, thin-events, event-notifications, api-v2]
---

## Overview

The [[source-stripe-api-v2-core-events-event-types|November public thin-event catalog]] identifies event types and trigger conditions. [[stripe-event-destinations|Event Destinations]] covers delivery configuration, while the [[source-stripe-api-events-types|v1 snapshot catalog]] covers a separate event payload format.

## Payload and retrieval

The [[source-stripe-api-v2-core-events-event-types|November public thin event type catalog]] lists v1 and v2 resource events. A thin notification has an unversioned payload. Stripe directs processors to fetch the versioned event or the resource's current state.

The v2 Event object exposes nullable authentication `context` for fetching the event or related resource, nullable `related_object` for referencing that resource, and nullable `snapshot_event` for thin events with a corresponding snapshot Event ID. See [[source-stripe-api-v2-core-events-object#Event envelope and references]].

The v2 Event by-ID route retrieves an Event created in the last 30 days. Its documented error is the generic 404 `not_found`. See [[source-stripe-api-v2-core-events-retrieve#Retrieve a recent Event by ID]].

- [[source-stripe-api-v2-core-events-object#November 2025 preview thin event envelope changes|November 2025 preview thin event envelope changes]] — The dated Event object change adds sparse `before` and `after` values for eleven explicitly listed event types.

- [[source-stripe-api-v2-core-events-event-types#September 2026 Endive thin events for v1 resources|September 2026 Endive thin events for v1 resources]] — September 2026 Endive general availability for supported API v1 resources and event destination migration

- [[source-stripe-custom-objects-events#November 2026 Stripe custom object thin events]] — Custom object event identity, record retrieval and destination scope.

- [[source-stripe-events-how-events-work#November 2026 how Stripe events work]] — November 2026 thin and snapshot payloads, permissions, retention, retries and missing-event recovery.
- [[source-stripe-events-set-up-events#November 2026 setting up Stripe event destinations]] — November 2026 webhook event format, signature checking, local testing and live setup.
- [[source-stripe-billing-scripts-configure#November 2026 Stripe script monitoring and debugging]] — November 2026 Billing script failure notification and full-event retrieval.

## Event API and taxonomy

- The [[source-stripe-api-v2-core-events|Core Events API v2 family]] maps List, Retrieve and destination Ping. It documents a 30-day Retrieve Event access window.

The v2 Events List looks back up to 30 days and supports a creation range, primary object lookup and up to 20 specific event types. The Endive meter example returns a v2 Event envelope for a v1 Billing Meter event type. See [[source-stripe-api-v2-core-events-list#List and filter events]].

## Account and money-management events

- [[source-stripe-api-v2-core-events-event-types#Trigger and family locators]] — Exact Account configuration and Money Management v2 event families, trigger descriptions and raw locators.

- [[source-stripe-api-v2-core-accounts-event-types]] — The narrower Accounts v2 thin-event reference and its configuration-related event names.

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-12-16-adds-semantic-events#December 29, 2026 · Adds semantic events|Adds semantic events]] — Stripe `2026-12-16.endive` release note on over 100 semantic thin v2 events, optional milestone subscriptions and SDK upgrades.

- [[source-stripe-changelog-endive-2026-10-28-semantic-thin-events-subscriptions-invoicing-financial-connections#December 29, 2026 · Adds semantic thin events for subscriptions, invoicing, and Financial Connections|Adds semantic thin events for subscriptions, invoicing, and Financial Connections]] — Stripe `2026-10-28.endive` release note on optional migration to semantic API v2 thin events for subscriptions, invoicing and Financial Connections.

- [[source-stripe-webhooks-thin-event-idempotency#December 29, 2026 · Handle duplicate snapshot and thin events|Handle duplicate snapshot and thin events]] — December 2026 Stripe webhook migration guide for sharing snapshot and thin event keys, falling back to the thin event ID when unpaired and releasing keys after processing failures.

- [[source-stripe-api-v2-core-events-event-types#December 29, 2026 · Types of events|Types of events]] — December 2026 Stripe public thin event catalog for v1 and v2 resources, with trigger conditions and required retrieval during processing.
