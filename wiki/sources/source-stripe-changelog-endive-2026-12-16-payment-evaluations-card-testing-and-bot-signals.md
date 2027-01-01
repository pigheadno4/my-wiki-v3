---
title: "Stripe — Adds card testing and bot signals to the Payment Evaluations API"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-radar]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/payment-evaluations-card-testing-and-bot-signals"
raw_files:
  - "stripe-changelog-endive-2026-12-16-payment-evaluations-card-testing-and-bot-signals-2026-12-29.md"
---

## December 29, 2026 · Adds card testing and bot signals to the Payment Evaluations API

Stripe’s December 16, 2026 Endive release documents `card_testing` and `bot` signals for identifying potential card testing attacks and automated payment activity before sending payments to a processor. API version `2026-12-16.endive` adds `requested_signals` to Payment Evaluation creation and both signals to the evaluation’s `signals` object.

- When creating a Payment Evaluation, include the desired signals and `fraudulent_payment` in `requested_signals`. Requesting `bot` additionally requires Radar Pro and a Radar Session supplied in `client_device_metadata_details.radar_session`.
- Upgrade to the corresponding SDK or send `Stripe-Version: 2026-12-16.endive` on direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if applicable. The SDK upgrade instructions specify a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-payment-evaluations-card-testing-and-bot-signals-2026-12-29|Adds card testing and bot signals to the Payment Evaluations API, December 29]] · What’s new and Impact, lines 7–15. Changes, lines 17–73. Upgrade, lines 75–163, including REST API instructions at lines 77–86 and language-specific SDK versions and rollback instructions at lines 88–163.

## Related

[[stripe]] · [[stripe-radar]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-payment-evaluations-card-testing-and-bot-signals-2026-12-29|December 29, 2026 · Adds card testing and bot signals to the Payment Evaluations API]]

