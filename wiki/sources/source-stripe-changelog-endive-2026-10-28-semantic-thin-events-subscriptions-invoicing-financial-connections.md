---
title: "Stripe — Adds semantic thin events for subscriptions, invoicing, and Financial Connections"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-thin-events]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/semantic-thin-events-subscriptions-invoicing-financial-connections"
raw_files:
  - "stripe-changelog-endive-2026-10-28-semantic-thin-events-subscriptions-invoicing-financial-connections-2026-12-29.md"
---

## December 29, 2026 · Adds semantic thin events for subscriptions, invoicing, and Financial Connections

Integrations that filter broad `*.updated` events can subscribe directly to specific business milestones. Stripe’s October 28, 2026 Endive release note documents approximately 50 semantic API v2 thin event types across subscriptions, invoicing and Financial Connections.

- Existing integrations require no changes. Examples include `v1.customer.subscription.active`, `v1.invoice.line_item_added` and separate events for successful and failed Financial Connections balance refreshes.
- Each thin event carries its type and a reference to the related object. Use the payload URL to retrieve the complete resource separately.
- For an upgrade, check the current API version in Workbench. Upgrade to the corresponding SDK version or, without an SDK, include `Stripe-Version: 2026-10-28.endive` in API requests. Upgrade webhook endpoint versions and test the integration, including Connect if applicable. The language-specific guides describe a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-semantic-thin-events-subscriptions-invoicing-financial-connections-2026-12-29|Adds semantic thin events for subscriptions, invoicing, and Financial Connections, December 29]] · What’s new, lines 9–17. Impact, line 21. Changes, lines 23–143. Upgrade, REST API lines 147–154 and language-specific instructions lines 158–233.

## Related

[[stripe]] · [[stripe-thin-events]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-semantic-thin-events-subscriptions-invoicing-financial-connections-2026-12-29|December 29, 2026 · Adds semantic thin events for subscriptions, invoicing, and Financial Connections]]

