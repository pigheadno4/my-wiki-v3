---
title: "Stripe — Adds support for creating disabled event destinations"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-event-destinations]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/create-disabled-event-destinations"
raw_files:
  - "stripe-changelog-endive-2026-12-16-create-disabled-event-destinations-2026-12-29.md"
---

## December 29, 2026 · Adds support for creating disabled event destinations

Stripe’s `2026-12-16.endive` release note documents an optional `status` parameter on `V2.Core.EventDestination#create`. Set it to `disabled` to create a destination before its endpoint is ready and prevent delivery attempts until you enable it.

Setting `status` to `enabled` or omitting it enables delivery immediately. The optional parameter leaves existing integrations unaffected.

For the upgrade, check the API version in Workbench. Use the corresponding SDK release or send `Stripe-Version: 2026-12-16.endive` on direct API requests. Upgrade the webhook endpoint API version and test the integration, including Connect if applicable. The SDK instructions also specify completing the upgrade in Workbench and allow 72 hours to roll back the API version.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-create-disabled-event-destinations-2026-12-29|Adds support for creating disabled event destinations, December 29]] · What’s new and Impact, lines 7–13. Changes, lines 15–63, lists the REST operation and SDK parameters. Upgrade, lines 65–153, gives REST instructions and individual SDK versions and rollback guidance.

## Related

[[stripe]] · [[stripe-event-destinations]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-create-disabled-event-destinations-2026-12-29|December 29, 2026 · Adds support for creating disabled event destinations]]

