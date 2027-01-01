---
title: "November 2026 Stripe CLI command reference"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/cli"
raw_files:
  - "stripe-cli-2026-11-07.md"
tags: [stripe, cli, webhooks, fixtures, api-testing]
---

## November 2026 Stripe CLI command reference

This is Stripe's November 7, 2026 public CLI reference. The command families below describe the capture's documented behavior. Consult the [[stripe-cli#Evidence Boundaries]] for version-specific package evidence and keep examples separate from observed account access, installed-version behavior, event delivery and payment outcomes.

## Installation and setup

The reference lists a platform installation script or npm and sends readers to the GitHub README for additional platforms and upgrade paths. Script installs check for same-major updates while the CLI is used. `STRIPE_NO_AUTO_UPDATE=1` or `auto_update = false` in the config disables them. The capture describes credential cleanup before uninstall separately from uninstalling the binary. `stripe agent setup` identifies supported Claude Code, Codex and Cursor clients and configures agent tooling. `--json` previews status and planned actions without making changes. See [[source-stripe-agents-plugin]] (raw lines 19–43, 302–331).

## Authentication and account contexts

Browser login pairs an individual user with the CLI. For versions newer than v1.50.0, an Administrator or IAM Admin must enable CLI access in the selected account/environment. Approved credentials use secure OS storage when available. The website describes non-interactive login starting automatically when standard input is not a terminal, emitting the browser URL, verification code and next command as JSON, then exiting before approval. After browser approval, follow the returned continuation. The documented completion step polls and stores credentials (lines 66–70). Use `login list` to inspect authorized contexts, `switch` to select one, `reauth` to change permissions or add contexts, and `logout` to revoke the current session and clear local credentials. With an authorized account ID, `switch` selects a sandbox unless `--live` is given. Legacy API-key projects have a separate `logout --all` credential cleanup path (lines 45–74, 109–190).

> [!warning] Contradiction
> Website line 57 says an already authenticated `stripe login` keeps the current session and documents `--new-session` for replacement. The separately retained [[stripe-cli#Version `1.50.11`: login reauthorization and device completion]] records ordinary login initiating reauthorization for an existing usable OAuth session. Its non-interactive path returns `browser_url` and `next_step` with `stripe login --complete-reauth`, with no verification code. Follow the returned continuation for the applicable flow. See the retained [[source-github-stripe-cli#Existing sessions and agent continuation|1.50.11 implementation summary]].

## Sandbox

Without login, `sandbox create` provisions a temporary sandbox with test keys and saves credentials to the local profile. The capture gives a seven-day claim window, requires `--email` for the signup prefill unless `--from-git` is supplied, makes the flags mutually exclusive, and says `sandbox claim` opens the claim URL. Login afterward obtains permanent keys. For an already logged-in user, the command opens Dashboard sandbox management (lines 206–243).

## Using Stripe API keys

Browser login is the documented preference. Interactive key entry, persistent `stripe config`, per-command `--api-key`, and environment variables are separate credential routes. The per-command flag overrides local configuration. The reference gives `STRIPE_API_KEY` and `STRIPE_DEVICE_NAME` precedence over other values. `stripe config` lists, sets, unsets, or opens configuration, and `--project-name` selects a named configuration (lines 341–390).

## Global flags

The capture lists account key, color, config path, device name, help, verbosity, project name, and version flags. It documents `--version` as a standalone flag. The request-specific `--live`, `--stripe-account`, and `--stripe-version` switches are described under their respective commands (lines 458–502, 1236–1249).

## Documentation lookup

`stripe docs` reads a documentation path. `docs api` resolves resource names, HTTP method and path, or event names, while `docs search` takes a text query. `--no-pager` and `--non-interactive` use stdout (lines 504–599).

## Logs tail

`logs tail` streams sandbox API request logs only. Among distinct filters a log entry must match each filter. Within a comma-separated value list it can match any value. The reference lists account/source, method, IP, path, request status, status-code and status-code-type filters, and JSON format (lines 606–703).

## Webhook commands

- `listen` can forward local, thin and Connect events, and offers signing-secret output, endpoint-config loading, JSON, and account-default versus `--latest` API version selection. Sandbox is the request default unless `--live` is selected (lines 705–764).
- `trigger` makes Stripe API requests, creates the objects a fixture needs, and can cause extra related events. The supported-event list and fixture overrides are separate from the webhook event taxonomy (lines 793–988).
- `events resend` documents a 30-day age limit, an explicit destination using `--webhook-endpoint` and `--account` for a connected-account event sent to a Connect endpoint (lines 990–1031).

> [!warning] Contradiction
> Website lines 709–740 describe snapshot events by default and thin events selected explicitly with `--thin-events`. The separately retained [[stripe-cli#Version `1.51.0`: explicit webhook subscriptions and account switching]] describes bare listen subscribing to both channels and unified `--events` classifying version-prefixed names as thin. Neither description establishes which package a reader has installed.

## Resources, HTTP commands and fixtures

Resource subcommands expose operations by object type. `get`, `post`, and `delete` send HTTP requests with their documented flags. The reference separately links the API reference for method, resource and parameter authority. Request mode and the selected account context are separate (lines 1087–1121, 1195–1249, 1390–1430, 1501–1541).

`fixtures` executes ordered JSON requests, references named earlier responses by dot path, and supports environment values and defaults. Its stated grammar uses `${...}`. The list-index illustration at line 1581 omits `$`; preserve the grammar and treat that printed example as inconsistent. An expected matching `expected_error_type` lets the fixture continue. A mismatched type fails it. The capture lists `--override`, `--add`, `--remove`, and `--skip` (lines 1566–1628).

## Additional commands

`completion` documents Bash and ZSH completion for macOS and Linux. Additional commands include `terminal quickstart` for Verifone P400, feedback, help, version/update check, and `open` for documented browser shortcuts with a live Dashboard option (lines 423–456, 1683–1905).

## Stripe Projects

This developer-preview plugin provisions or links third-party services. Local state, encrypted vault cache, and plaintext environment files stay outside commits. Shared project state can be committed. Paid provisioning requires billing setup, while removing a service deprovisions and deletes it at the provider irreversibly. The reference distinguishes finding services from provisioning, local environment syncing from credential rotation, and sharing service definitions from sharing secrets (lines 1907–1946, 2026–2258, 2322–2437).

## Stripe pay

This preview plugin supports same-currency USD, GBP and USDC transfers for eligible US and UK businesses. The sender needs a funded Stripe Treasury financial account and the recipient needs a Treasury financial account or payout-enabled bank account linked to their Stripe profile. Verify the active account and use an exact recipient handle or profile network ID. The documentation instructs users to choose the exact recipient if candidates must be located (lines 2449–2457).

In agent mode, review with the user the returned source financial account, recipient, amount, currency, fee, delivery timing, internal note and memo. The reference requires user confirmation before adding `--yes` and passing the exact reviewed source account, recipient, amount and currency (lines 2462–2479).

- `approval_url` with `next_step.command` is resumable. Wait for the user to confirm approval, then use the returned command exactly. A resume checks once. If still pending, return the link and wait. Resumable requests expire after five minutes. An expired or rejected request sends no transfer. Do not reuse its approval ID, and restart review only if the user explicitly asks to start over.
- `approvals_dashboard_url` without `next_step` means Stripe sends automatically after approval, with no rerun or polling.
- `--dry-run`, including its confirmed variant, validates the workflow without sending money or creating a profile, recipient, approval request, or outbound payment (lines 2481–2488, 2514–2527).

## Stripe Tools

The public-preview Tools plugin requires Stripe CLI 1.43.5 or later in this capture. It looks up account operations by keyword and exposes each operation as a direct subcommand with named flags. `--body` accepts a JSON object and named flags override matching JSON values. Requests default to a sandbox. Use `--live` for a live operation, as shown in the captured branding mutation example (lines 2623–2652, 2715–2726). The Atlas pointer covers draft preparation with document review, payment, signature and submission in the Dashboard. See [[source-stripe-atlas-agents#CLI tools plugin and resume]] (lines 2579–2652).

## Further information

The reference describes a Docker image with key/device settings and a volume requirement for login persistence. The website describes default-on telemetry for command-use, errors, timing, platform/CLI version and detected agent-name metadata, and excludes credentials, Stripe account data, personal information, code and paths, command arguments, and flag values from that description (lines 2751–2771). The separately retained [[source-github-stripe-cli#Telemetry in `1.50.0`|1.50.0 implementation summary]] lists selected flags and merchant/account context as telemetry metadata. The two sources do not establish the contents of the selected flags or equate context metadata with arbitrary Stripe account data. Use `STRIPE_CLI_TELEMETRY_OPTOUT=1` or `true` to disable it. Stripe identifies the repository's license as Apache 2.0 (lines 2736–2797).

## Related Pages

- [[stripe]] and [[stripe-cli#Checkout-Relevant Workflows]] — provider and CLI integration workflows.
- [[stripe-cli#Evidence Boundaries]], [[source-github-stripe-cli]], and [[changelog-github-stripe-cli]] — separately versioned package history and retained implementation scope.
- [[source-stripe-agents-plugin]] — November agent setup guide.
- [[source-stripe-atlas-agents#CLI tools plugin and resume]] — dedicated Atlas draft workflow.

## Raw Sources

- [[raw/stripe-cli-2026-11-07|Stripe CLI command reference, 2026-11-07]]
