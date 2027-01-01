---
title: "Stripe — sandbox"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-cli]
canonical_url: "https://docs.stripe.com/cli/sandbox"
raw_files:
  - "stripe-cli-sandbox-2026-12-29.md"
  - "stripe-cli-sandbox-2026-11-07.md"
---

## December 29, 2026 · sandbox

For logged-in users, `stripe sandbox create [name]` creates a sandbox in the account and copies live settings and data by default. Logged-out users who pass an API key get Dashboard management, while those without credentials can create a claimable sandbox without a Stripe account.

- For logged-in interactive creation, the CLI prompts for a missing sandbox name. With `--non-interactive` under an active live account, supply a name and run `stripe login` afterward to authorize CLI access. For claimable creation or the Dashboard fallback, the flag prints output without waiting for input.
- To start blank, log in with an active live account and use `--create-blank` with `--country <code>`. The two-letter country code is valid only with that flag. Showing creation headers with `--show-headers` also requires an active live account login.
- For claimable creation, use either `--email` or `--from-git`, never both. Git inference requires `git config user.email`. Optional `--full-name` overrides the inferred name.
- The CLI saves temporary credentials to the profile. The test key allows 1,000 requests per key in a fixed three-day window and 50 requests per second per key. Claim within seven days before credentials expire. `stripe sandbox claim` opens a browser link, or prints it with `--non-interactive`. Complete the link to a new or existing Stripe account, then replace the temporary key with a regular sandbox API key for regular limits.

On November 7, 2026, logged-in creation opened Dashboard management and logged-out creation was described as provisioning temporary test credentials. The guide directed users to run `stripe login` after claiming for permanent keys (lines 7–13, 19–23). On December 29, 2026, logged-in creation provisions an account sandbox and copies live settings and data by default. Dashboard management applies to logged-out users passing an API key. Only the credential-free path is described as claimable. The seven-day claim window remains, with explicit linking to a new or existing account and key replacement for regular limits (lines 13–28). December also specifies blank creation, a Git email prerequisite, a full-name override and the name and subsequent login needed for non-interactive creation under an active live account (November lines 27–37, December lines 32–51).

Evidence — [[raw/stripe-cli-sandbox-2026-12-29|sandbox, December 29]] · December 29, 2026, Subcommands lines 11–28, Flags for sandbox create lines 30–51, Flags for sandbox claim lines 53–56 and Examples lines 58–113.

## Related

[[stripe]] · [[stripe-cli]]

## Raw Sources

- [[raw/stripe-cli-sandbox-2026-12-29|December 29, 2026 · sandbox]]

- [[raw/stripe-cli-sandbox-2026-11-07|Previous November 7 capture for comparison]]

