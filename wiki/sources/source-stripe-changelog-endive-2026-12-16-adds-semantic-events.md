---
title: "Stripe — Adds semantic events"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-thin-events]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/adds-semantic-events"
raw_files:
  - "stripe-changelog-endive-2026-12-16-adds-semantic-events-2026-12-29.md"
---

## December 29, 2026 · Adds semantic events

Integrations that filter broad `*.updated` notifications can subscribe directly to specific resource milestones through event destinations. Stripe’s `2026-12-16.endive` release note documents over 100 semantic thin v2 events and typed classes for all promoted events in the latest official SDKs at the time.

- Direct subscriptions are optional. Stripe gives `v1.customer.subscription.past_due` and `v1.account.requirements_changed` as examples.
- To upgrade, check the API version in Workbench. Use the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-12-16.endive` on API requests. Upgrade the webhook endpoint API version and test the integration, including Connect if used.
- The SDK instructions specify Ruby `v22.0.0`, Python `v17.2.0`, PHP `v24.0.0`, Java `v35.0.0`, Node.js `v23.3.0`, Go `v87.3.0` and .NET `v53.3.0`. They direct developers to complete the API version upgrade in Workbench after testing and give a 72-hour rollback window.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-adds-semantic-events-2026-12-29|Adds semantic events, December 29]] · What’s new and Impact, lines 7–17. Changes lists REST API and SDK event classes at lines 19–331. Upgrade covers REST API at lines 335–344 and individual SDKs at lines 346–421.

## Related

[[stripe]] · [[stripe-thin-events]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-adds-semantic-events-2026-12-29|December 29, 2026 · Adds semantic events]]

