---
title: "Stripe — Adds support for specifying card-on-file usage when saving or charging cards"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-payment-intents]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/card-on-file-usage-indicators-support"
raw_files:
  - "stripe-changelog-endive-2026-10-28-card-on-file-usage-indicators-support-2026-12-29.md"
---

## December 29, 2026 · Adds support for specifying card-on-file usage when saving or charging cards

Stripe’s `2026-10-28.endive` release adds separate `payment_method_options.card` fields for declaring intended use when saving a card and actual usage when charging a saved card off-session. Stripe uses these declarations to represent transactions to card networks and support network compliance.

- Use `setup_credential_usage` when saving a card with a `SetupIntent` or a `PaymentIntent` that sets `setup_future_usage`.
- Use `stored_credential_usage` when charging a saved card off-session. The resulting `Charge` returns the value in `payment_method_details.card.stored_credential_usage`.
- Card networks require businesses storing customers’ cards to identify intended use. Stripe says existing integrations require no changes for this release.
- To adopt the release, check the API version in Workbench, upgrade to the corresponding SDK or send `Stripe-Version: 2026-10-28.endive` directly, upgrade webhook endpoint versions and test the integration, including Connect if applicable. The language-specific upgrade instructions allow 72 hours to roll back a Workbench version upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-card-on-file-usage-indicators-support-2026-12-29|Adds support for specifying card-on-file usage when saving or charging cards, December 29]] · What’s new, lines 9–14 · Impact, lines 18–20 · Changes → REST API, lines 24–30 · Upgrade → REST API, lines 90–99 and language-specific instructions, lines 101–176

## Related

[[stripe]] · [[stripe-payment-intents]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-card-on-file-usage-indicators-support-2026-12-29|December 29, 2026 · Adds support for specifying card-on-file usage when saving or charging cards]]

