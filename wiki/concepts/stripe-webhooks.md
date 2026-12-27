---
title: "Receiving Stripe webhooks"
type: concept
category: technology
tags: [stripe, webhooks, events]
---

## Overview

A webhook endpoint receives event notifications from Stripe. Choose the delivery format and API version for the integration, then follow the relevant guide for signature verification, event handling and testing. The migration guide covers moving a snapshot event integration to thin events.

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
