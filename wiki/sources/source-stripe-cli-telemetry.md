---
title: "Stripe — Telemetry"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-cli]
canonical_url: "https://docs.stripe.com/cli/telemetry"
raw_files:
  - "stripe-cli-telemetry-2026-12-29.md"
  - "stripe-cli-telemetry-2026-11-07.md"
---

## December 29, 2026 · Telemetry

The Stripe CLI collects usage telemetry by default, including the active Stripe account ID, a random identifier saved locally, API request IDs, flag names and some command arguments. Users can opt out by setting `STRIPE_CLI_TELEMETRY_OPTOUT=1`.

- Telemetry includes command frequency, error rates and types, execution times, operating system, CLI version and the names of detected AI coding agents.
- Unexpected-error reports include the error message and stack trace with API keys, secrets and email addresses removed.
- Stripe excludes API keys, authentication credentials, personal information, source code, file contents, flag values and Stripe account business data.
- After editing a shell startup file or running `setx` on Windows, open a new terminal session for the opt-out to take effect.

November 7, 2026 excluded command arguments, any Stripe account data, identifiable data, file names and paths. December 29, 2026 explicitly includes some arguments, flag names, the active account ID, a locally generated and saved random identifier, API request IDs and redacted unexpected-error messages and stack traces. December excludes business data from the account, personal information, source code and file contents, without repeating the file-name and path exclusions. Both exclude credentials and flag values and enable telemetry by default (November lines 7–25, December lines 7–24).

November documented `1` or `true` for `STRIPE_CLI_TELEMETRY_OPTOUT`, with single-session and persistent examples. December specifies `1` and adds the new-terminal instruction after shell startup file changes or Windows `setx` (November lines 35–47, December lines 26–28). The edits establish neither when collection changed in the CLI nor whether `true` stopped working.

Evidence — [[raw/stripe-cli-telemetry-2026-12-29|Telemetry, December 29]] · December 29, 2026, lines 7–17 for defaults and collected data, lines 19–24 for exclusions and lines 26–28 for opting out.

## Related

[[stripe]] · [[stripe-cli]]

## Raw Sources

- [[raw/stripe-cli-telemetry-2026-12-29|December 29, 2026 · Telemetry]]

- [[raw/stripe-cli-telemetry-2026-11-07|Previous November 7 capture for comparison]]

