---
title: "Stripe — Migrate from snapshot events to thin events"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/webhooks/migrate-snapshot-to-thin-events"
raw_files:
  - "stripe-webhooks-migrate-snapshot-to-thin-events-2026-11-07.md"
tags: [stripe, webhooks]
---

## Overview

The November 7, 2026 guide described how to migrate a Stripe webhook integration from snapshot events to thin events using two destinations, validate the new handler in shadow mode, deduplicate overlapping writes and retire the snapshot destination after confirming stability.

## Key takeaways and detail locators

- The guide required completing the entire migration in a sandbox before live mode. Prerequisites included access to endpoint code, permission to create destinations, monitoring and logging, signature verification and a server configured to accept requests only from Stripe’s IP addresses. It directed developers to use a restricted API key with `Write` access to event destinations and `Read` access to relevant resources instead of a secret key. L87–L97
- Add a separate thin route that initially verifies signatures and acknowledges valid notifications with HTTP 200. Create a thin destination through the Dashboard or API using the corresponding `v1.`-prefixed subscriptions. Keep the two signing secrets separate and verify the raw request body before parsing JSON. L111–L153, L155–L196, L504–L516
- Thin notifications omit `changes`. Retrieve the complete event with `fetchEvent()` or `GET /v2/core/events/:id`. Check for `changes` before reading it because the hash is null when there are no changed values to report, including resource creation. When present, `changes.before` and `changes.after` contain only changed properties and supply the old and new values previously read from `data.previous_attributes` and `data.object`. Individual property values can be null. L19–L21, L41–L58, L77–L85
- `fetchRelatedObject()` or a request to `related_object.url` returns the complete resource in its latest state, which can differ from its state at event time. The guide described thin notification payloads and destination configuration as stable across API upgrades. Fetched resources and complete events follow the integration’s current API version. `2026-09-30.endive` was an example version. L9, L83, L118, L175, L528–L530
- Run shadow mode for at least 24–48 hours. Have the thin handler fetch details and log intended actions without writing to the database. Compare those logs with actual snapshot behavior, check signatures, fetch latency and errors, and resolve discrepancies before enabling writes. L198–L215, L292–L307
- When one action triggers both formats during migration, the thin event’s `snapshot_event` contains the original snapshot ID. Log both IDs for correlation. The example used the snapshot handler’s `event.id` and the thin handler’s `event.snapshot_event || event.id` against a shared unique key. It recorded the key before the business write, so it did not establish exactly-once processing if that write failed. L15, L303–L325, L334–L364, L385–L397, L426–L457
- After clean shadow validation, enable thin writes and keep both handlers writing for a few hours to one day at most. Monitor duplicate detection, database state, errors and fetch overhead. If problems arise, disable thin writes and investigate using the snapshot handler as the reference. L305–L313, L462–L473
- Once thin processing is reliable, disable the snapshot destination to stop delivery while retaining its handler. Monitor the thin-only flow. If it remains stable, delete the snapshot destination, remove its handler and signing secret, and update runbooks. The guide recommended migrating by event type and completing the transition within a few weeks. L475–L494, L518–L526

## Related

- [[stripe]]
- [[stripe-webhooks]]

## Raw Sources

- [[raw/stripe-webhooks-migrate-snapshot-to-thin-events-2026-11-07|webhooks/migrate-snapshot-to-thin-events · 2026-11-07]]
