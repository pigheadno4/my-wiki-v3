---
title: "November 2026 Stripe CLI login"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/cli/login"
raw_files:
  - "stripe-cli-login-2026-11-07.md"
tags: [stripe, cli, authentication, oauth, api-keys]
---

## November 2026 Stripe CLI login

The November 7, 2026 login page documents a browser pairing flow. The CLI shows a pairing code and opens the Stripe Dashboard, where the user confirms the code and selects permitted accounts, sandboxes and live mode. For CLI versions **newer than `v1.50.0`**, an Administrator or IAM Admin first enables CLI access for the selected account and environment under Dashboard **Settings → Team and security → MCP and CLI access**. Login and revocation apply to the individual user. After approval the CLI stores credentials in the OS secure store when available and refreshes the session automatically (raw lines 5–11).

The guide routes account discovery to `login list`, context selection to `switch`, permission changes or added contexts to `reauth`, and revocation and local credential cleanup to `logout`. `--interactive` enables manual API-key entry. The website says already-authenticated `stripe login` keeps the current session and describes `--new-session` as revoking that authentication and opening a new one (lines 13–33). See [[source-stripe-cli-reference#Authentication and account contexts]] for the dated website versus package discrepancy and [[stripe-cli#Authentication and Tooling Changes in `1.50.1`]] for the separately retained revocation-failure path.

### Non-interactive browser handoff

The website activation is explicit with `--non-interactive` or automatic when standard input is not a terminal. It prints `browser_url`, `verification_code`, and `next_step` as JSON and exits. After browser approval, the guide directs the operator to run the returned `next_step` promptly. The documented `--complete` continuation polls the supplied URL for approval and saves credentials. The capture leaves timeout, credential-store fallback, and runtime success unspecified (lines 26–30, 43–55). Follow the command returned by the applicable flow. The separately retained [[source-github-stripe-cli#Existing sessions and agent continuation]] describes the `1.50.11` existing-usable-OAuth reauthorization branch, with its own output shape and continuation.

## Related Pages

- [[stripe]] and [[stripe-cli#Checkout-Relevant Workflows]] — provider and CLI authentication workflows.
- [[source-stripe-cli-reference#Authentication and account contexts]] and [[source-stripe-cli-reference#Using Stripe API keys]] — umbrella command reference and credential routes.
- [[source-github-stripe-cli#Existing sessions and agent continuation]] — retained package behavior with separate version scope.

## Raw Sources

- [[raw/stripe-cli-login-2026-11-07|Stripe CLI login, 2026-11-07]]
