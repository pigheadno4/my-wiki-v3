---
title: "Stripe — Additional commands"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-cli]
canonical_url: "https://docs.stripe.com/cli/additional_commands"
raw_files:
  - "stripe-cli-additional-commands-2026-12-29.md"
  - "stripe-cli-additional-commands-2026-11-07.md"
---

## December 29, 2026 · Additional commands

`stripe open` Dashboard shortcuts default to `/test/` URLs and do not follow the sandbox selected in the CLI. Select the intended sandbox in the Dashboard to work with its data, or use `--live` to open live mode.

- Use `stripe open --list` to inspect supported browser shortcuts. Use `stripe version` to check the CLI version and update availability.
- Recommended installations automatically install patch and minor updates by default as the CLI is used. Set `STRIPE_NO_AUTO_UPDATE` to disable automatic updates. Alternate installations might require platform-specific update steps from the CLI readme.
- Stripe says `stripe terminal quickstart` is no longer included. It supported only the deprecated Verifone P400. For simulated-reader testing, follow the linked Connect to a reader guide.

November 7, 2026 described the Dashboard default as a sandbox and offered `--live`. December 29, 2026 specifies `/test/` URLs, explains that shortcuts ignore the CLI sandbox selection and directs users to select a sandbox in the Dashboard. The live option remains (November lines 100–104, 192–193, December lines 44–48, 136–137).

The documented shortcuts changed from `dashboard/connect/collected` to `dashboard/connect/collected-fees`, `dashboard/products` to `dashboard/subscriptions/products`, `dashboard/tax` to `dashboard/tax-rates` and `dashboard/terminal/hardware/orders` to `dashboard/terminal/hardware_orders`. The products destination moved from `/test/products` to `/test/subscriptions/products`, and settings moved from `/settings` to `/test/settings`. The other three destinations stayed the same (November lines 130–131, 164–175, December lines 74–75, 108–119).

November documented a P400 quickstart with `--api-key` as its only supported flag. December explicitly reports its removal and points to simulated-reader testing. December also adds installation-specific automatic update guidance while retaining the version check. The November feedback and help sections disappear from this page without an explicit command removal notice (November lines 9–97, December lines 9–42).

Evidence — [[raw/stripe-cli-additional-commands-2026-12-29|Additional commands, December 29]] · December 29, 2026 · `open` lines 42–171, especially 46, 74–75, 108–119 and 131–137. `version` lines 9–26, Update the Stripe CLI lines 28–34 and `terminal quickstart` lines 36–40.

## Related

[[stripe]] · [[stripe-cli]]

## Raw Sources

- [[raw/stripe-cli-additional-commands-2026-12-29|December 29, 2026 · Additional commands]]

- [[raw/stripe-cli-additional-commands-2026-11-07|Previous November 7 capture for comparison]]

