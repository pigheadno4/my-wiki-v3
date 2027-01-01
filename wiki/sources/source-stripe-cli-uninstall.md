---
title: "Stripe — Uninstall the Stripe CLI"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-cli]
canonical_url: "https://docs.stripe.com/cli/uninstall"
raw_files:
  - "stripe-cli-uninstall-2026-12-29.md"
  - "stripe-cli-uninstall-2026-11-07.md"
---

## December 29, 2026 · Uninstall the Stripe CLI

Run `stripe logout --all` to remove your login credentials before uninstalling the Stripe CLI. For the recommended installer, then delete the CLI installation directory and configuration files for your operating system.

- On macOS and Linux, the recommended installer uses `~/.stripe/bin` and configuration defaults to `~/.config/stripe`.
- On Windows, the corresponding paths are `%USERPROFILE%\.stripe\bin` and `%USERPROFILE%\.config\stripe`.
- Use `STRIPE_INSTALL_DIR` if you set it during installation. If you set `XDG_CONFIG_HOME`, use its `stripe` subdirectory for configuration.
- If you installed the CLI another way, uninstall it using that same method.

The November 7, 2026 guide opened with npm uninstall guidance and gave configuration cleanup paths and Windows deletion commands (lines 7–11). The December 29, 2026 guide explicitly adds installation directory deletion, identifies the recommended installer’s platform defaults and directs users to the directory specified by `STRIPE_INSTALL_DIR` at installation (lines 7–9). Both retain logout before removal, the `XDG_CONFIG_HOME` configuration override and the instruction to use the original method for alternate installations (November lines 9–13, December lines 7–13). The revised wording does not establish that npm support ended.

Evidence — [[raw/stripe-cli-uninstall-2026-12-29|Uninstall the Stripe CLI, December 29]] · Uninstall the Stripe CLI, lines 7–13

## Related

[[stripe]] · [[stripe-cli]]

## Raw Sources

- [[raw/stripe-cli-uninstall-2026-12-29|December 29, 2026 · Uninstall the Stripe CLI]]

- [[raw/stripe-cli-uninstall-2026-11-07|Previous November 7 capture for comparison]]

