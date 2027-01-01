---
title: "Stripe — Adds support for EUR currency and SEPA networks to Financial Addresses"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/financial-addresses-eur-currency-sepa-networks-support"
raw_files:
  - "stripe-changelog-endive-2026-10-28-financial-addresses-eur-currency-sepa-networks-support-2026-12-29.md"
---

## December 29, 2026 · Adds support for EUR currency and SEPA networks to Financial Addresses

Stripe’s Money Management API v2 release `2026-10-28.preview` adds `eur` for creating Financial Addresses with IBAN credentials to receive SEPA transfers. It replaces `sepa_credit_transfer` with `sepa` for Financial Addresses and Received Credits, breaking requests and comparisons that use the old value.

- Set `bank_account.currency` to `eur` when creating a Financial Address to receive euro transfers through SEPA. Replace the old network value in Financial Address credit simulation requests using `network` and Received Credit response checks using `bank_transfer.network`.
- Check the current API version in Workbench. Upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-10-28.preview`. Upgrade webhook endpoint API versions and test against the preview, including Connect if used.
- The change tables list enum additions for Python, Java and Node.js and mark Ruby, PHP, Go and .NET SDKs unaffected. The language-specific upgrade instructions still recommend the latest SDK and a Workbench upgrade after testing, with 72 hours to roll back the API version.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-financial-addresses-eur-currency-sepa-networks-support-2026-12-29|Adds support for EUR currency and SEPA networks to Financial Addresses, December 29]] · What’s new and Why is this a breaking change? (L7–15), Impact (L17–19), Changes (L21–65), Upgrade → REST API (L67–78) and language-specific upgrade instructions (L80–155).

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-financial-addresses-eur-currency-sepa-networks-support-2026-12-29|December 29, 2026 · Adds support for EUR currency and SEPA networks to Financial Addresses]]

