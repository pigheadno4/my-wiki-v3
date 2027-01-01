---
title: "Stripe — Adds timestamp support to Subscription billing cycle anchor updates"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-subscriptions]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/billing-cycle-anchor-timestamp-update"
raw_files:
  - "stripe-changelog-endive-2026-12-16-billing-cycle-anchor-timestamp-update-2026-12-29.md"
---

## December 29, 2026 · Adds timestamp support to Subscription billing cycle anchor updates

Stripe’s `2026-12-16.preview` changelog documents how integrations can reset a flexible-mode Subscription’s billing cycle anchor to a specific Unix timestamp independent of the API call time. It also covers previewing the upcoming invoice and setting the anchor when resuming a paused Subscription.

- For Subscription updates, set `billing_cycle_anchor.type` to `timestamp` and `billing_cycle_anchor.timestamp` to the new anchor time. Use `proration_behavior` to control proration. Consult the linked billing-period reset guide for timestamp validity rules.
- To preview the invoice impact, pass the Subscription ID in `subscription` and set `subscription_details.billing_cycle_anchor` on the preview Invoice request. Resume accepts the timestamp through `billing_cycle_anchor`.
- Send `Stripe-Version: 2026-12-16.preview` on direct REST requests or upgrade to the corresponding beta SDK. Upgrade webhook endpoint versions and test the integration, including Connect if applicable. The SDK instructions give a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-billing-cycle-anchor-timestamp-update-2026-12-29|Adds timestamp support to Subscription billing cycle anchor updates, December 29]] · What’s new and Impact, lines 7–21. Changes, REST API and SDK tables, lines 23–107. Upgrade, REST API and language-specific beta versions, lines 109–197.

## Related

[[stripe]] · [[stripe-subscriptions]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-billing-cycle-anchor-timestamp-update-2026-12-29|December 29, 2026 · Adds timestamp support to Subscription billing cycle anchor updates]]

