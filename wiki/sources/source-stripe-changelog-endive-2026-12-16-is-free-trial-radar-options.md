---
title: "Stripe — Adds a Radar free trial indicator to Payment Intents and Setup Intents"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-radar]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/is-free-trial-radar-options"
raw_files:
  - "stripe-changelog-endive-2026-12-16-is-free-trial-radar-options-2026-12-29.md"
---

## December 29, 2026 · Adds a Radar free trial indicator to Payment Intents and Setup Intents

Stripe’s December 16, 2026 Endive release documents `radar_options.is_free_trial` on creation and confirmation of both `PaymentIntent` and `SetupIntent`. An explicit `true` or `false` overrides Radar’s inference from subscription trial settings or metadata.

- Omission preserves the last explicit value. Radar continues to infer trial status only if the integration has never supplied a value. A change at confirmation supersedes the creation value.
- Integrations using free trial abuse prevention should set `true` for trial starts so Radar can evaluate and potentially block transactions unlikely to lead to payment after the trial.
- For `2026-12-16.endive`, upgrade to the corresponding SDK or send `Stripe-Version: 2026-12-16.endive` on direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect where applicable. The SDK instructions specify a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-is-free-trial-radar-options-2026-12-29|Adds a Radar free trial indicator to Payment Intents and Setup Intents, December 29]] · What’s new, lines 7–11. Impact, lines 13–15. Changes, lines 17–73. Upgrade, lines 75–163.

## Related

[[stripe]] · [[stripe-radar]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-is-free-trial-radar-options-2026-12-29|December 29, 2026 · Adds a Radar free trial indicator to Payment Intents and Setup Intents]]

