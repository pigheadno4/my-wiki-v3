---
title: "Stripe — Adds support for vaulted bank account credentials, payout methods, and outbound setup intents in API v2"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/vaulted-bank-account-credentials-payout-methods-outbound-setup-intents"
raw_files:
  - "stripe-changelog-endive-2026-10-28-vaulted-bank-account-credentials-payout-methods-outbound-setup-intents-2026-12-29.md"
---

## December 29, 2026 · Adds support for vaulted bank account credentials, payout methods, and outbound setup intents in API v2

Global Payouts integrations can use `Outbound Setup Intents` to set up payout methods for outbound payments and transfers, then retrieve the resulting `Payout Method`. The release also covers vaulted GB and US bank account credentials and requires `Stripe-Version` set to `2026-10-28.endive` for production, including for existing integrations.

- Both GB and US vaulted bank accounts support creation, retrieval, listing, archiving and unarchiving. The note documents sending and confirming microdeposits and adding a Fedwire routing number specifically for US accounts.
- Use `Payout Methods Bank Account Specs` to retrieve country-specific requirements. `Payout Methods` supports retrieval, listing, archiving and unarchiving. The `v2.money_management.payout_method.created` and `v2.money_management.payout_method.updated` events report creation and updates.
- Check the API version in Workbench. Upgrade to the corresponding SDK or set the version header directly on requests if you use no SDK. Upgrade webhook endpoint versions and test the integration, including Connect if applicable. The SDK instructions describe a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-vaulted-bank-account-credentials-payout-methods-outbound-setup-intents-2026-12-29|Adds support for vaulted bank account credentials, payout methods, and outbound setup intents in API v2, December 29]] · What’s new and Impact, lines 7–21. Changes, REST API, lines 25–45 and SDK tables, lines 47–199. Upgrade, REST API, lines 203–212 and SDK instructions, lines 214–289.

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-vaulted-bank-account-credentials-payout-methods-outbound-setup-intents-2026-12-29|December 29, 2026 · Adds support for vaulted bank account credentials, payout methods, and outbound setup intents in API v2]]

