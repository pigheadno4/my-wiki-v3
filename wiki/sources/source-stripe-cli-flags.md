---
title: "Stripe — Global Flags"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-cli]
canonical_url: "https://docs.stripe.com/cli/flags"
raw_files:
  - "stripe-cli-flags-2026-12-29.md"
  - "stripe-cli-flags-2026-11-07.md"
---

## December 29, 2026 · Global Flags

For `stripe provision`, pass service configuration as JSON to `--config` instead of a CLI configuration file path. The December 29, 2026 Stripe CLI reference also documents `trace` as the most verbose log level and `error` as showing only errors.

- Global flags generally work alongside command-specific flags and arguments. Use `--version` or `-v` alone to print the CLI version.
- `--config` normally selects a CLI configuration file and defaults to `$HOME/.config/stripe/config.toml`. The JSON exception applies to `stripe provision`, an alias for `stripe projects add`.
- `--api-key` selects the account associated with the supplied secret key. `--project-name` selects a named configuration within one file and defaults to `default`.
- `--log-level` defaults to `info`. Choose `trace` for more detail than `debug` or `error` for errors alone.

On November 7, 2026, the guide described flags for every command and documented `--config` only as a CLI configuration file path. On December 29, 2026, it qualified how global flags combine with command-specific options and documented JSON service configuration for `stripe provision` (November lines 7, 25–26, December lines 7, 25–28). November described `error` as showing every log including errors. December says it shows only errors and adds `trace` above `debug` in verbosity. The `info` default and standalone `--version` guidance remain unchanged (November lines 34–43, 48–49, December lines 36–47, 52–53). Neither capture identifies a CLI release that introduced these behaviors.

Evidence — [[raw/stripe-cli-flags-2026-12-29|Global Flags, December 29]] · Global Flags, lines 5–9, and Flags, lines 11–53, especially `--config` at 25–28, `--log-level` at 36–47 and `--version` at 52–53.

## Related

[[stripe]] · [[stripe-cli]]

## Raw Sources

- [[raw/stripe-cli-flags-2026-12-29|December 29, 2026 · Global Flags]]

- [[raw/stripe-cli-flags-2026-11-07|Previous November 7 capture for comparison]]

