---
title: "Stripe — feedback"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-cli]
canonical_url: "https://docs.stripe.com/cli/feedback"
raw_files:
  - "stripe-cli-feedback-2026-12-29.md"
  - "stripe-cli-feedback-2026-11-07.md"
---

## December 29, 2026 · feedback

`stripe feedback` submits feedback about any part of Stripe directly from the terminal using a CLI login or API key. Stripe cannot respond through this channel. Use Stripe Support for account or integration help.

- Supply `--sentiment` as `positive`, `negative`, or `neutral`. Both `--message` and `--context` require 10 to 2,000 characters each. Context describes what you were trying to do (lines 17–24).
- Interactive terminals prompt for missing required values. In a non-interactive terminal or with `--json`, pass all three required flags. `--json` disables prompts and prints the result as JSON (lines 9, 32–33).
- `--feature` optionally identifies the product area. `--actor` defaults to `agent` for a recognized coding agent and `human` otherwise (lines 26–30).

On November 7, 2026, `stripe feedback` printed directions to GitHub issues for CLI bugs and a feedback form for feature requests (lines 7–26). On December 29, 2026, the same command documents authenticated submission across Stripe products, with prompts or explicit flags for required inputs. The example shows a recorded feedback ID (lines 7–13, 17–33, 39–47). Neither capture identifies the CLI release that introduced the change or establishes that the earlier channels closed.

Evidence — [[raw/stripe-cli-feedback-2026-12-29|feedback, December 29]] · December 29, 2026 · `feedback` lines 5–13, `Flags` lines 15–33, `Examples` lines 35–47

## Related

[[stripe]] · [[stripe-cli]]

## Raw Sources

- [[raw/stripe-cli-feedback-2026-12-29|December 29, 2026 · feedback]]

- [[raw/stripe-cli-feedback-2026-11-07|Previous November 7 capture for comparison]]

