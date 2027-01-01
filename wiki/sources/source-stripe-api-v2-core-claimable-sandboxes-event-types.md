---
title: "Stripe — Claimable Sandbox event types"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-sandboxes]
canonical_url: "https://docs.stripe.com/api/v2/core/claimable-sandboxes/event-types"
raw_files:
  - "stripe-api-v2-core-claimable-sandboxes-event-types-2026-12-29.md"
---

## December 29, 2026 · Claimable Sandbox event types

Integrations processing Stripe Claimable Sandbox thin events must fetch either the versioned event from the API or the sandbox’s current state. The `expiring` event gives seven days’ warning, while `expired` signals actual expiry.

Stripe lists five public thin events under `v2.core.claimable_sandbox` for creation (`created`), claim (`claimed`), object updates (`updated`), impending expiry (`expiring`) and expiry (`expired`). The thin event payload is unversioned, and Stripe describes the event list as evolving.

Evidence — [[raw/stripe-api-v2-core-claimable-sandboxes-event-types-2026-12-29|Claimable Sandbox event types, December 29]] · L7 for thin event processing and payload versioning, L9–15 under API event types for event names and triggers.

## Related

[[stripe]] · [[stripe-sandboxes]]

## Raw Sources

- [[raw/stripe-api-v2-core-claimable-sandboxes-event-types-2026-12-29|December 29, 2026 · Claimable Sandbox event types]]

