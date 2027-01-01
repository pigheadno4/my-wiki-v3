---
title: "Stripe — Adds dashboard access to the Account Links v2 API"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-accounts-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/dashboard-access-use-case-account-links-v2"
raw_files:
  - "stripe-changelog-endive-2026-11-18-dashboard-access-use-case-account-links-v2-2026-12-29.md"
---

## December 29, 2026 · Adds dashboard access to the Account Links v2 API

The November 18, 2026 Endive release documents `account_dashboard` for platforms creating Account Links v2 to redirect Standard and Express v2 connected accounts to their Stripe-hosted Dashboard. Login Links v1 supports only Express accounts.

- Set `use_case.type` to `account_dashboard` when creating the link. The release also adds this type to the returned Account Link object.
- Each Dashboard link works once and expires after 5 minutes. After consumption or expiry, the link redirects the account to the `refresh_url` supplied in the request.
- Upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-11-18.endive`. Upgrade webhook endpoint versions and test the integration, including Connect if used.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-dashboard-access-use-case-account-links-v2-2026-12-29|Adds dashboard access to the Account Links v2 API, December 29]] · What’s new and Impact, lines 7–15. Changes → REST API, lines 19–27. Upgrade → REST API, lines 93–102, and SDK-specific instructions, lines 104–179.

## Related

[[stripe]] · [[stripe-accounts-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-dashboard-access-use-case-account-links-v2-2026-12-29|December 29, 2026 · Adds dashboard access to the Account Links v2 API]]

