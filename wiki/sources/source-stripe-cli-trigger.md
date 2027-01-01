---
title: "Stripe — trigger"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-cli]
canonical_url: "https://docs.stripe.com/cli/trigger"
raw_files:
  - "stripe-cli-trigger-2026-12-29.md"
  - "stripe-cli-trigger-2026-11-07.md"
---

## December 29, 2026 · trigger

If a later fixture step references a step skipped with `stripe trigger --skip`, the trigger fails at that later step. For local webhook testing, `stripe trigger <event>` sends Stripe API requests that create the necessary objects and may generate additional events.

- Run `stripe trigger --help` for the full supported list. The website lists only some events. Use the step names printed in `Setting up fixture for: <name>` when choosing steps to skip (lines 18–19, 163–164).
- Use `--stripe-account <account_id>` to set the connected-account header. Use `--override`, `--add` or `--remove` to change resource parameters. Editing the fixture in your default IDE with `--edit` is incompatible with those three flags and `--skip` (lines 151–167).
- The event descriptions limit `account.application.deauthorized` delivery to the related application and exclude negative transactions from `balance.available` (lines 20–25).

On November 7, 2026, `--skip` showed `--skip cus_jenny_rosen`. On December 29, 2026, the reference directs users to printed fixture step names and warns that a later step referencing a skipped step fails there (both captures, lines 163–164). November presented the page as the supported list and suggested `stripe help trigger`. December calls it partial and directs users to `stripe trigger --help`, already shown in November’s example (both captures, line 19, November lines 185–188, December lines 191–194). December makes `<account_id>` explicit while retaining the same connected-account header description (both captures, lines 151–152). The invoice example adds a `payment_method` step and execution messages (November lines 171–182, December lines 171–188). These edits do not establish a new CLI release, a change in supported events or a universal fixture sequence.

Evidence — [[raw/stripe-cli-trigger-2026-12-29|trigger, December 29]] · December 29, 2026 · `trigger` lines 7–14, `Arguments` lines 16–147, `Flags` lines 149–167, `Examples` lines 169–206.

## Related

[[stripe]] · [[stripe-cli]]

## Raw Sources

- [[raw/stripe-cli-trigger-2026-12-29|December 29, 2026 · trigger]]

- [[raw/stripe-cli-trigger-2026-11-07|Previous November 7 capture for comparison]]

