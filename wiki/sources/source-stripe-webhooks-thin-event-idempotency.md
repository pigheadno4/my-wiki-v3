---
title: "Stripe — Handle duplicate snapshot and thin events"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-thin-events]
canonical_url: "https://docs.stripe.com/webhooks/thin-event-idempotency"
raw_files:
  - "stripe-webhooks-thin-event-idempotency-2026-12-29.md"
---

## December 29, 2026 · Handle duplicate snapshot and thin events

During a Stripe snapshot-to-thin webhook migration, both handlers can receive the same logical event. Share an idempotency key so only the first handler to save it processes the event.

- Use `event.id` for snapshot events. For thin events, retrieve the complete event and use its `snapshot_event`, falling back to `event.id` when there is no corresponding snapshot event.
- Save the key in a shared store that rejects duplicate inserts. Return `200` for a duplicate without processing it again. If processing fails after insertion, delete the key before returning an error so Stripe’s retry can proceed.
- Verify webhook signatures and allow traffic only from Stripe’s IP addresses. The guide illustrates the pattern with SQLite and JavaScript. The thin handler example uses API version `2026-09-30.endive`.

Evidence — [[raw/stripe-webhooks-thin-event-idempotency-2026-12-29|Handle duplicate snapshot and thin events, December 29]] · Lines 5–17 cover migration, key selection and processing order. Lines 19–57 show SQLite storage, duplicate detection and failure recovery. Line 59 covers webhook security. Lines 61–105 show the snapshot handler and lines 107–155 show the thin handler.

## Related

[[stripe]] · [[stripe-thin-events]]

## Raw Sources

- [[raw/stripe-webhooks-thin-event-idempotency-2026-12-29|December 29, 2026 · Handle duplicate snapshot and thin events]]

