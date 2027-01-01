---
title: "Stripe — Adds support for Global Payouts capabilities in the Accounts v2 API"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-global-payouts]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/global-payouts-capabilities-accounts-api-v2"
raw_files:
  - "stripe-changelog-endive-2026-10-28-global-payouts-capabilities-accounts-api-v2-2026-12-29.md"
---

## December 29, 2026 · Adds support for Global Payouts capabilities in the Accounts v2 API

Stripe’s October 28, 2026 release note documents bank account and card recipient capabilities on Accounts v2 create and update requests for Global Payouts. API version `2026-10-28.endive` also adds per-currency default payout methods to the Account object and update parameters.

- Under `configuration.recipient.capabilities`, the Account object and create and update requests include `bank_accounts`, `bank_accounts.local` and `cards`.
- If your integration uses `default_outbound_destination`, migrate to `defaults.payout_methods` on the Account. Map each currency to a Payout Method ID. The REST table lists this field for Account updates and the Account object only.
- Upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-10-28.endive` with API requests. Upgrade webhook endpoint versions and test the integration, including Connect if used.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-global-payouts-capabilities-accounts-api-v2-2026-12-29|Adds support for Global Payouts capabilities in the Accounts v2 API, December 29]] · What’s new, lines 9–13. Impact, lines 17–19. Changes → REST API, lines 25–32. Upgrade → REST API, lines 107–112.

## Related

[[stripe]] · [[stripe-global-payouts]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-global-payouts-capabilities-accounts-api-v2-2026-12-29|December 29, 2026 · Adds support for Global Payouts capabilities in the Accounts v2 API]]

