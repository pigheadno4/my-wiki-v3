---
title: "Stripe — Adds SEPA Instant network support for Global Payouts"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-global-payouts]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/global-payouts-sepa-instant-network-support"
raw_files:
  - "stripe-changelog-endive-2026-12-16-global-payouts-sepa-instant-network-support-2026-12-29.md"
---

## December 29, 2026 · Adds SEPA Instant network support for Global Payouts

Stripe’s `2026-12-16.endive` release note documents how Global Payouts senders can request SEPA Instant for near-real-time payouts to eligible EU recipients. Senders configure the recipient’s v2 `Account` before selecting the preferred network on an `OutboundPayment` or `PayoutIntent`.

- Request `sepa_instant` under `configuration.recipient.capabilities.bank_accounts` when creating or updating the recipient’s `Account`. Track `bank_accounts.sepa_instant` through recipient capability status events.
- Select `sepa_instant` in `to.payout_method_options.bank_account.preferred_networks` when creating either payout object. The REST API also lists this option for `PayoutIntent` updates. `PayoutIntent` fee estimates can include SEPA Instant network fees.
- Check the API version in Workbench. Upgrade to the corresponding SDK or send `Stripe-Version: 2026-12-16.endive` on direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if applicable. The SDK upgrade instructions specify a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-global-payouts-sepa-instant-network-support-2026-12-29|Adds SEPA Instant network support for Global Payouts, December 29]] · What’s new and Impact, lines 7–17. Changes → REST API, lines 21–30, and SDK tables, lines 32–97. Upgrade, lines 99–187.

## Related

[[stripe]] · [[stripe-global-payouts]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-global-payouts-sepa-instant-network-support-2026-12-29|December 29, 2026 · Adds SEPA Instant network support for Global Payouts]]

