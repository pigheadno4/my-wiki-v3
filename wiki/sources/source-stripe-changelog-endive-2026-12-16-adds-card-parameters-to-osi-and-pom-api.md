---
title: "Stripe — Makes card Payout Method creation using Outbound Setup Intents generally available"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/adds-card-parameters-to-osi-and-pom-api"
raw_files:
  - "stripe-changelog-endive-2026-12-16-adds-card-parameters-to-osi-and-pom-api-2026-12-29.md"
---

## December 29, 2026 · Makes card Payout Method creation using Outbound Setup Intents generally available

Stripe’s `2026-12-16.endive` release documents general availability of `payout_method_data.card` on Outbound Setup Intent creation and update. Integrations with additional access can submit raw card details to create or modify v2 card Payout Methods without using a preview API version.

Contact Stripe support to request access. The `card` object includes `number`, `exp_month`, `exp_year`, and `currency`. To upgrade, use the corresponding SDK version or send `Stripe-Version: 2026-12-16.endive` on direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if applicable.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-adds-card-parameters-to-osi-and-pom-api-2026-12-29|Makes card Payout Method creation using Outbound Setup Intents generally available, December 29]] · What’s new and Impact, lines 9–15. Changes, lines 17–65. Upgrade, lines 67–155.

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-adds-card-parameters-to-osi-and-pom-api-2026-12-29|December 29, 2026 · Makes card Payout Method creation using Outbound Setup Intents generally available]]

