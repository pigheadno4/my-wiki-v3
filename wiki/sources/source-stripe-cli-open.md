---
title: "Stripe — open"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-cli]
canonical_url: "https://docs.stripe.com/cli/open"
raw_files:
  - "stripe-cli-open-2026-12-29.md"
  - "stripe-cli-open-2026-11-07.md"
---

## December 29, 2026 · open

`stripe open` opens Stripe documentation or the Dashboard in your browser. Dashboard shortcuts default to `/test/` URLs and ignore the CLI's selected sandbox, so select the intended sandbox in the Dashboard to work with its data.

Use `stripe open <shortcut>` to open a listed page, `--list` to see supported shortcuts and `--live` to open the Dashboard in live mode. The guide shows `stripe open --live --list` for listing live-mode destinations.

On November 7, 2026, the guide described the default as running in a sandbox and offered `--live` for Dashboard pages with `/test/` URLs (lines 9 and 99–100). On December 29, 2026, it specifies that Dashboard shortcuts default to `/test/` URLs independently of the CLI's selected sandbox. Users must select the intended sandbox in the Dashboard to work with its data. The live option remains (lines 9 and 99–100). Both captures also differ in the documented shortcuts for collected fees, products, tax rates and Terminal hardware orders, and the settings URL now includes `/test/` (both dates, lines 37–38, 71–82). The edits do not establish when CLI behavior changed or whether older shortcut names still work.

Evidence — [[raw/stripe-cli-open-2026-12-29|open, December 29]] · Lines 7–16 for browser navigation and sandbox selection, 17–92 for shortcut destinations, 94–100 for flags and 102–134 for examples.

## Related

[[stripe]] · [[stripe-cli]]

## Raw Sources

- [[raw/stripe-cli-open-2026-12-29|December 29, 2026 · open]]

- [[raw/stripe-cli-open-2026-11-07|Previous November 7 capture for comparison]]

