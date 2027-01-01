---
title: "Stripe — completion"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-cli]
canonical_url: "https://docs.stripe.com/cli/completion"
raw_files:
  - "stripe-cli-completion-2026-12-29.md"
  - "stripe-cli-completion-2026-11-07.md"
---

## December 29, 2026 · completion

Stripe CLI users on macOS and Linux can run `stripe completion` to generate a completion script for Bash, fish or zsh. The CLI prints instructions for adding the script to the user's shell profile.

Follow the printed instructions to add the script to your profile. Optionally select `bash`, `fish` or `zsh` with `--shell`. If omitted, the CLI attempts to detect the platform automatically. Windows is unsupported.

On November 7, 2026, the guide listed Bash and ZSH and said `stripe completion` displayed instructions based on the platform and shell (lines 7–13, 19–24). On December 29, 2026, it also lists fish and explains that the CLI creates a script before printing instructions for adding it to your profile (lines 7–11, 15–22). Both captures retain automatic platform detection by default and exclude Windows. The edit does not establish which CLI release introduced fish support.

Evidence — [[raw/stripe-cli-completion-2026-12-29|completion, December 29]] · `completion`, lines 7–11 · `Flags`, lines 13–22 · `Examples`, lines 24–36

## Related

[[stripe]] · [[stripe-cli]]

## Raw Sources

- [[raw/stripe-cli-completion-2026-12-29|December 29, 2026 · completion]]

- [[raw/stripe-cli-completion-2026-11-07|Previous November 7 capture for comparison]]

