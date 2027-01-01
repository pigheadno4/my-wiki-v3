---
title: "Stripe — Updates the settlement currency property on Financial Addresses"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/financial-addresses-settlement-currency"
raw_files:
  - "stripe-changelog-endive-2026-10-28-financial-addresses-settlement-currency-2026-12-29.md"
---

## December 29, 2026 · Updates the settlement currency property on Financial Addresses

The `2026-10-28.preview` release of Financial Addresses v2 removes `settlement_currency` from create requests and changes the response property from optional to required. It defaults to the associated bank account’s currency.

Before upgrading, remove `settlement_currency` from Financial Address create requests if your integration sends it. Check your API version in Workbench, upgrade to the corresponding SDK or send `Stripe-Version: 2026-10-28.preview` without an SDK, and upgrade webhook endpoint API versions. Test against the preview, including Connect if used. The language-specific instructions call for the latest SDK and a Workbench upgrade after testing, with a 72-hour rollback window.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-financial-addresses-settlement-currency-2026-12-29|Updates the settlement currency property on Financial Addresses, December 29]] · What’s new and Why is this a breaking change? (L7–16), Impact (L18–20), Changes (L22–90), Upgrade (L92–180).

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-financial-addresses-settlement-currency-2026-12-29|December 29, 2026 · Updates the settlement currency property on Financial Addresses]]

