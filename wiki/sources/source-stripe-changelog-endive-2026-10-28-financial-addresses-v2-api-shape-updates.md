---
title: "Stripe — Updates the Financial Addresses v2 API shape"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/financial-addresses-v2-api-shape-updates"
raw_files:
  - "stripe-changelog-endive-2026-10-28-financial-addresses-v2-api-shape-updates-2026-12-29.md"
---

## December 29, 2026 · Updates the Financial Addresses v2 API shape

The `2026-10-28.preview` release of Financial Addresses v2 removes `last4` from ABA, IBAN and sort code details, renames ABA `account_holder_address` to `address` and moves IBAN `country` to `bank_account.country`. Previously optional `account_number` fields in ABA and sort code details and `iban` in IBAN details become required.

Before upgrading, remove obsolete field reads and update code that treats the newly required fields as optional. Check the current API version in Workbench, upgrade the corresponding SDK or send `Stripe-Version: 2026-10-28.preview` without an SDK, and upgrade webhook endpoint versions. Test the integration against the preview and test Connect if used. The language-specific checklists call for the latest SDK and a final Workbench upgrade after testing, with 72 hours to roll back the API version. The REST checklist omits that final step and rollback window.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-financial-addresses-v2-api-shape-updates-2026-12-29|Updates the Financial Addresses v2 API shape, December 29]] · What’s new and Impact (L7–30), Changes under REST API (L34–45) and SDKs (L47–124), Upgrade under REST API (L128–137) and SDKs (L139–214).

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-financial-addresses-v2-api-shape-updates-2026-12-29|December 29, 2026 · Updates the Financial Addresses v2 API shape]]

