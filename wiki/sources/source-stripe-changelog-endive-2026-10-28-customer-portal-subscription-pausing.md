---
title: "Stripe — Adds subscription pausing to the customer portal"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-subscriptions-pause]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/customer-portal-subscription-pausing"
raw_files:
  - "stripe-changelog-endive-2026-10-28-customer-portal-subscription-pausing-2026-12-29.md"
---

## December 29, 2026 · Adds subscription pausing to the customer portal

Stripe’s `2026-10-28.endive` release note documents optional customer self-service subscription pausing in the redesigned customer portal. Existing portal integrations are unaffected unless you enable the feature.

- Set `features.subscription_pause.enabled` to `true` in the portal configuration. Set `features.subscription_pause.duration` to offer predefined pause durations.
- To direct a customer to a specific subscription’s pause flow, create a portal session with `flow_data.type` set to `subscription_pause` and the subscription ID in `flow_data.subscription_pause.subscription`. Creating the session directs the customer to the flow and does not establish that the subscription has paused.
- For the REST API upgrade, check the current version in Workbench and upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-10-28.endive`. Upgrade webhook endpoint versions and test the integration, including Connect if applicable. The language-specific instructions describe a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-customer-portal-subscription-pausing-2026-12-29|Adds subscription pausing to the customer portal, December 29]] · What’s new, lines 9–11. Impact, line 15. Changes, lines 17–89. Upgrade, REST API lines 93–102 and SDK instructions lines 104–179.

## Related

[[stripe]] · [[stripe-subscriptions-pause]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-customer-portal-subscription-pausing-2026-12-29|December 29, 2026 · Adds subscription pausing to the customer portal]]

