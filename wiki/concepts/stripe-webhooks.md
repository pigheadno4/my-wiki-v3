---
title: "Receiving Stripe webhooks"
type: concept
category: technology
tags: [stripe, webhooks, events]
---

## Overview

**December 29, 2026.** The [[source-stripe-webhooks#December 29, 2026 · Receive Stripe events in your webhook endpoint|receiving guide]] allows up to seven days of overlap during secret rotation, up from 24 hours in November. Verify the original body and timestamp against the endpoint secret. At least one `v1` signature must match and the signed timestamp must fall within tolerance. The optional debugging fields are unsigned.

For snapshot events, the guide names both the account version at event creation and the destination version without resolving precedence. Follow the [[source-stripe-webhooks-versioning#December 29, 2026 · Handle webhook versioning|snapshot endpoint upgrade steps]] for snapshot version changes. Thin notification payloads are unversioned. An API or SDK upgrade requires no change to the thin destination configuration. A [[source-stripe-webhooks-migrate-snapshot-to-thin-events#December 29, 2026 · Migrate from snapshot events to thin events|migration to thin events]] uses a separate destination, shadow validation and a shared deduplication key.

A webhook endpoint receives event notifications from Stripe. Choose a delivery format and, for snapshot events, an API version, then follow the relevant guide for signature verification, event handling and testing. The migration guide covers moving a snapshot event integration to thin events.

## Sources

- [[source-stripe-webhooks]] — Webhook receiving guide covering snapshot and Clover+ thin handlers, Connect and organization scopes, signature verification, testing and delivery recovery.
- [[source-stripe-webhooks-migrate-snapshot-to-thin-events]] — Webhook migration guide covering snapshot-to-thin field mapping, shadow validation, shared idempotency keys, rollback and snapshot destination retirement.
- [[source-stripe-webhooks-quickstart]] — Interactive webhook quickstart covering thin event delivery, request verification, SDK retrieval and sandbox testing.
- [[source-stripe-webhooks-versioning]] — Guide to staged API version upgrades, retries and rollback for snapshot webhook endpoints.

## Related

- [[stripe-event-destinations]]
- [[stripe-webhook-endpoints]]
- [[stripe-thin-events]]
- [[stripe]]

## December 2026 documentation

- [[source-stripe-webhooks#December 29, 2026 · Receive Stripe events in your webhook endpoint|Receive Stripe events in your webhook endpoint]] — Stripe webhook receiving guide for snapshot and Clover+ thin handlers, Connect and organization scopes, signature verification, testing and delivery recovery.
- [[source-stripe-webhooks-quickstart#December 29, 2026 · Set up and deploy a webhook|Set up and deploy a webhook]] — Interactive Stripe webhook quickstart for thin notifications, signature verification, SDK retrieval and sandbox CLI event selection.
- [[source-stripe-webhooks-migrate-snapshot-to-thin-events#December 29, 2026 · Migrate from snapshot events to thin events|Migrate from snapshot events to thin events]] — Stripe webhook migration guide covering parallel snapshot and thin destinations, retry-safe key handling and snapshot retirement.
- [[source-stripe-webhooks-versioning#December 29, 2026 · Handle webhook versioning|Handle webhook versioning]] — Stripe guide to snapshot webhook API version upgrades, creating a disabled Dashboard destination and preserving rollback retries.
