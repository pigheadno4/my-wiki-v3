---
title: "Stripe — Adds support for non-controlled connected accounts in the Accounts v2 API"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-accounts-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/non-controlled-accounts-in-accounts-v2"
raw_files:
  - "stripe-changelog-endive-2026-12-16-non-controlled-accounts-in-accounts-v2-2026-12-29.md"
---

## December 29, 2026 · Adds support for non-controlled connected accounts in the Accounts v2 API

Stripe’s `2026-12-16.endive` release note says Accounts v2 list results now include connected accounts the platform doesn’t exclusively control. Platforms can retrieve these accounts and make limited updates.

- Check `defaults.responsibilities.application_controller` relative to the calling application. `self` means the caller controls the account, `other` means another application controls it and `null` means no application controls it.
- Event destinations offer thin events `v2.core.account.connected` and `v2.core.account.disconnected` when a non-controlled account connects to or disconnects from the platform or app. For these accounts, `v2.core.account.updated` omits change details. Retrieve the account for its current state.
- Upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-12-16.endive`. Upgrade webhook endpoint API versions and test the integration, including Connect if used.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-non-controlled-accounts-in-accounts-v2-2026-12-29|Adds support for non-controlled connected accounts in the Accounts v2 API, December 29]] · What’s new, lines 9–22. Impact, line 26. Changes, lines 30–110. Upgrade, lines 112–200.

## Related

[[stripe]] · [[stripe-accounts-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-non-controlled-accounts-in-accounts-v2-2026-12-29|December 29, 2026 · Adds support for non-controlled connected accounts in the Accounts v2 API]]

