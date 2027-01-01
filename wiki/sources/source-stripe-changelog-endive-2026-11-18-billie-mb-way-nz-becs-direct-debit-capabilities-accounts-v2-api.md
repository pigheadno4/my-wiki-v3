---
title: "Stripe — Adds Billie, MB WAY, and NZ BECS Direct Debit capabilities to the Accounts v2 API"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-accounts-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/billie-mb-way-nz-becs-direct-debit-capabilities-accounts-v2-api"
raw_files:
  - "stripe-changelog-endive-2026-11-18-billie-mb-way-nz-becs-direct-debit-capabilities-accounts-v2-api-2026-12-29.md"
---

## December 29, 2026 · Adds Billie, MB WAY, and NZ BECS Direct Debit capabilities to the Accounts v2 API

Stripe’s `2026-11-18.endive` release adds Merchant capability requests for Billie, MB WAY and NZ BECS Direct Debit to Accounts v2 Create and Update. Previously available only through Accounts v1, all three require `card_payments`.

- Set `requested` to `true` under the chosen `configuration.merchant.capabilities` entry. Check `status` and `status_details` on the returned Account to determine the capability’s state.
- If your integration validates `capability` in `requirements` or `future_requirements`, or `updated_capability` in Merchant capability status update events, accept `billie_payments`, `mb_way_payments` and `nz_bank_account_becs_debit_payments`.
- Upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-11-18.endive`. Upgrade webhook endpoint versions and test the integration, including Connect if used. The SDK instructions allow 72 hours to roll back the API version after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-billie-mb-way-nz-becs-direct-debit-capabilities-accounts-v2-api-2026-12-29|Adds Billie, MB WAY, and NZ BECS Direct Debit capabilities to the Accounts v2 API, December 29]] · What’s new, lines 9–11. Impact, line 15. Changes → REST API, lines 23–27. SDK mappings, lines 29–89. Upgrade, lines 91–179.

## Related

[[stripe]] · [[stripe-accounts-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-billie-mb-way-nz-becs-direct-debit-capabilities-accounts-v2-api-2026-12-29|December 29, 2026 · Adds Billie, MB WAY, and NZ BECS Direct Debit capabilities to the Accounts v2 API]]

