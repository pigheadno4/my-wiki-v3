---
title: "Stripe — Adds reject and unreject methods to Accounts v2"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-accounts-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/v2-reject-unreject-apis"
raw_files:
  - "stripe-changelog-endive-2026-12-16-v2-reject-unreject-apis-2026-12-29.md"
---

## December 29, 2026 · Adds reject and unreject methods to Accounts v2

The December 16, 2026 `2026-12-16.endive` release documents Accounts v2 `Reject` for platforms responsible for connected-account losses to stop a connected account from accepting payments and moving money out of its balance, with an option to preserve Stripe balance payouts. It also adds the Account `rejection` property and `Unreject` to reverse the platform’s own rejection.

- A platform cannot reject a Global Payouts recipient without the `merchant` configuration. It can still update a rejected account.
- Set `preserve_operations` to `["payouts"]` to preserve Stripe balance payouts. Other payout restrictions still apply. Call `Reject` again to change `reason` or `preserve_operations`. Each call replaces both values, so include `payouts` every time preservation is intended.
- `Unreject` reverses the platform’s own v1 or v2 rejection. Stripe-imposed restrictions remain in place. Existing integrations can continue using v1 `Reject` without migrating.
- To adopt the release, upgrade to the corresponding SDK or send `Stripe-Version: 2026-12-16.endive` on REST requests without an SDK. Upgrade webhook endpoint versions and test the integration, including Connect where applicable.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-v2-reject-unreject-apis-2026-12-29|Adds reject and unreject methods to Accounts v2, December 29]] · What’s new, lines 7–15. Impact, lines 17–19. Changes, lines 21–101. Upgrade, lines 103–191, including REST API instructions at lines 105–114 and SDK-specific versions and rollback guidance at lines 116–191.

## Related

[[stripe]] · [[stripe-accounts-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-v2-reject-unreject-apis-2026-12-29|December 29, 2026 · Adds reject and unreject methods to Accounts v2]]

