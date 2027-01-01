---
title: "Stripe — Adds admin menu passcode to Terminal configurations"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-terminal]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/terminal-configuration-admin-menu-passcode"
raw_files:
  - "stripe-changelog-endive-2026-10-28-terminal-configuration-admin-menu-passcode-2026-12-29.md"
---

## December 29, 2026 · Adds admin menu passcode to Terminal configurations

Stripe’s October 28, 2026 Endive release documents remote configuration and retrieval of custom Terminal reader admin menu passcodes. It adds `reader_security` to the Terminal Configuration object and its create and update operations.

Terminal readers have a default five-digit passcode. Set `reader_security[admin_menu_passcode]` to configure access to the reader’s admin menu. Send an empty string only when you intend to remove the passcode.

For `2026-10-28.endive`, check your API version in Workbench. Upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-10-28.endive`. Upgrade webhook endpoint versions and test the integration, including Connect if applicable. The language-specific upgrade instructions give a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-terminal-configuration-admin-menu-passcode-2026-12-29|Adds admin menu passcode to Terminal configurations, December 29]] · What’s new and Impact, lines 7–15. Changes, lines 17–65. Upgrade, REST API lines 69–78 and language-specific instructions lines 80–155.

## Related

[[stripe]] · [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-terminal-configuration-admin-menu-passcode-2026-12-29|December 29, 2026 · Adds admin menu passcode to Terminal configurations]]

