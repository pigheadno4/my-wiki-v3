---
title: "November 2026 Stripe CLI command reference"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/cli"
raw_files:
  - "stripe-cli-2026-12-29.md"
  - "stripe-cli-2026-11-07.md"
tags: [stripe, cli, webhooks, fixtures, api-testing]
---

## December 29, 2026 · Stripe CLI reference

Use the Stripe CLI to manage API objects, inspect sandbox request logs and test webhook delivery. The December 29, 2026 reference distinguishes sandbox creation by credential state, requires explicit event selection for forwarding and separates financial-account transfers from Checkout payment links.

- Logged-in `sandbox create` copies live settings and data by default. A blank sandbox requires an active live account login and `--create-blank --country <code>`. Logged-out API-key users get Dashboard management. Without credentials, use either `--email` or `--from-git` with Git email configured. Claim within seven days and replace the temporary key for regular limits. Temporary keys allow 1,000 requests per key per fixed three-day window and 50 requests per second per key (lines 316–354).
- For `listen`, select named snapshot or thin events with `--events`, or choose `--all-snapshot` or `--all-thin`. `*` is unsupported and each forwarding URL accepts only one format. `--events-from` defaults to your account and connected accounts. Use `@self` or `@accounts` to narrow the source. Resend connected-account events from the last 30 days with `--account`, never `--stripe-account`. Specify a platform Connect endpoint subscribed to that type or use the local Connect endpoint with a running listener (lines 606–643, 915–956).
- Stripe pay financial-account transfers are in preview for eligible US and UK businesses making same-currency USD, GBP or USDC transfers. Senders need a funded Stripe Treasury financial account. Recipients need a Treasury financial account or a payout-enabled bank account linked to their Stripe profile. Authenticate through OAuth as an Administrator or Super Administrator, or use a restricted key with Write access to Stripe Profiles, Money Management and Approval Requests. Verify the active account and exact recipient (lines 2497–2524).
- For agent or scripted transfers, use `--format json --dry-run`. If multiple source accounts qualify, ask the user to choose. Before submitting, review the source financial account, recipient, amount, currency, fee, delivery timing, internal note and memo with the user. After the user confirms, remove `--dry-run`, explicitly pass the selected `--financial-account` and preserve the exact recipient, amount and currency. If `confirmation_required` returns, review the returned details with the user before rerunning the same command with `-y` (lines 2540–2549).
- For `approval_url` with `next_step.command`, wait for the user to confirm approval and run the exact returned command. A resume checks once. If pending, return the link and wait. Resumable requests expire after five minutes. Rejection or expiry sends nothing. Never reuse that approval ID. Restart from review only if the user explicitly asks to start over. With `approvals_dashboard_url` and no `next_step`, Stripe sends automatically after approval. Do not rerun or poll (lines 2551–2558).
- If the sender lacks an eligible financial account or the recipient lacks transfer setup, Stripe pay offers the recipient's configured payment link when available. Insufficient funds or currency errors alone do not trigger this fallback. Returning or opening the URL or using `-y` does not pay. Transfer arguments do not carry over. The user enters the amount, checks the currency and completes Checkout (lines 2532–2536).

On November 7, 2026, logged-in sandbox creation opened Dashboard management and the forwarding example supplied only a URL. On December 29, 2026, logged-in creation provisions an account sandbox, logged-out API-key users get Dashboard management, and forwarding without explicit event selection fails (November lines 208–224, 709–746, 781–785, December lines 316–331, 606–643).

November documented `terminal quickstart` for the Verifone P400. December explicitly says the command is no longer included, identifies that reader as deprecated and directs readers to simulated-reader testing (November lines 1687–1704, December lines 1822–1826).

November described Stripe pay review with `--agent` or `--json` before `--yes`. December directs agents to `--format json --dry-run` before confirmed submission and documents the separate Checkout fallback. The financial-account eligibility requirements, user review before submission and two approval paths remain (November lines 2451–2488, December lines 2497–2505, 2532–2558).

November excluded command arguments and any Stripe account data from telemetry. December includes some arguments, flag names, the active Stripe account ID, a locally generated identifier, API request IDs and unexpected-error reports with API keys, secrets and email addresses removed. Both describe default-on telemetry and exclude credentials and flag values. December specifies `STRIPE_CLI_TELEMETRY_OPTOUT=1` and a new terminal session after changing shell startup settings or using Windows `setx` (November lines 2751–2771, 2781–2793, December lines 2817–2840).

Evidence — [[raw/stripe-cli-2026-12-29|Stripe CLI reference, December 29]] · December 29, 2026 — `login` lines 210–238, `sandbox` 316–359, `listen` 604–675, `trigger` 712–724 and 868–872, `events resend` 915–956, `fixtures` 1497–1559, `terminal quickstart` 1822–1826, Stripe pay 2497–2558, telemetry 2817–2840.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe CLI command reference

This is Stripe's November 7, 2026 public CLI reference. The command families below describe the capture's documented behavior. Consult the [[stripe-cli#Evidence Boundaries]] for version-specific package evidence and keep examples separate from observed account access, installed-version behavior, event delivery and payment outcomes.

## Installation and setup

The reference lists a platform installation script or npm and sends readers to the GitHub README for additional platforms and upgrade paths. Script installs check for same-major updates while the CLI is used. `STRIPE_NO_AUTO_UPDATE=1` or `auto_update = false` in the config disables them. The capture describes credential cleanup before uninstall separately from uninstalling the binary. `stripe agent setup` identifies supported Claude Code, Codex and Cursor clients and configures agent tooling. `--json` previews status and planned actions without making changes. See [[source-stripe-agents-plugin]] (raw lines 19–43, 302–331).

- [[raw/stripe-cli-agent-setup-2026-11-07]] — Exact website agent setup and plan-only inspection reference.

- [[raw/stripe-cli-completion-2026-11-07]] — Exact website shell completion and activation choices.

- [[raw/stripe-cli-install-2026-11-07]] — Exact website CLI installation guidance and official installer reference.

- [[raw/stripe-cli-uninstall-2026-11-07]] — Exact website uninstall guidance and package-manager boundary.

- [[raw/stripe-cli-upgrade-2026-11-07]] — Exact website CLI upgrade path, supported install methods and automatic updates.

## Authentication and account contexts

Browser login pairs an individual user with the CLI. For versions newer than v1.50.0, an Administrator or IAM Admin must enable CLI access in the selected account/environment. Approved credentials use secure OS storage when available. The website describes non-interactive login starting automatically when standard input is not a terminal, emitting the browser URL, verification code and next command as JSON, then exiting before approval. After browser approval, follow the returned continuation. The documented completion step polls and stores credentials (lines 66–70). Use `login list` to inspect authorized contexts, `switch` to select one, `reauth` to change permissions or add contexts, and `logout` to revoke the current session and clear local credentials. With an authorized account ID, `switch` selects a sandbox unless `--live` is given. Legacy API-key projects have a separate `logout --all` credential cleanup path (lines 45–74, 109–190).

> [!warning] Contradiction
> Website line 57 says an already authenticated `stripe login` keeps the current session and documents `--new-session` for replacement. The separately retained [[stripe-cli#Version `1.50.11`: login reauthorization and device completion]] records ordinary login initiating reauthorization for an existing usable OAuth session. Its non-interactive path returns `browser_url` and `next_step` with `stripe login --complete-reauth`, with no verification code. Follow the returned continuation for the applicable flow. See the retained [[source-github-stripe-cli#Existing sessions and agent continuation|1.50.11 implementation summary]].

- [[raw/stripe-cli-config-2026-11-07]] — Exact website CLI configuration keys and project/profile behavior.

- [[source-stripe-cli-login#November 2026 Stripe CLI login]] — Dated browser login and non-interactive authentication flow.

- [[raw/stripe-cli-login-list-2026-11-07]] — Exact website authorized account and sandbox contexts listing.

- [[raw/stripe-cli-logout-2026-11-07]] — Exact website logout reference and profile/session scope.

- [[raw/stripe-cli-reauth-2026-11-07]] — Exact website authorization refresh and existing session reference.

- [[raw/stripe-cli-switch-2026-11-07]] — Exact website account context switching and explicit modes.

## Sandbox

Without login, `sandbox create` provisions a temporary sandbox with test keys and saves credentials to the local profile. The capture gives a seven-day claim window, requires `--email` for the signup prefill unless `--from-git` is supplied, makes the flags mutually exclusive, and says `sandbox claim` opens the claim URL. Login afterward obtains permanent keys. For an already logged-in user, the command opens Dashboard sandbox management (lines 206–243).

- [[raw/stripe-cli-sandbox-2026-11-07]] — Exact website sandbox command and temporary claim reference.

- [[raw/stripe-get-started-2026-11-07]] — Stripe getting started documentation navigation.

- [[raw/stripe-get-started-use-cases-2026-11-07]] — Dated Stripe use-case navigation.

## Using Stripe API keys

Browser login is the documented preference. Interactive key entry, persistent `stripe config`, per-command `--api-key`, and environment variables are separate credential routes. The per-command flag overrides local configuration. The reference gives `STRIPE_API_KEY` and `STRIPE_DEVICE_NAME` precedence over other values. `stripe config` lists, sets, unsets, or opens configuration, and `--project-name` selects a named configuration (lines 341–390).

- [[raw/stripe-cli-api-keys-2026-11-07]] — Exact website key and environment selection reference.

## Global flags

The capture lists account key, color, config path, device name, help, verbosity, project name, and version flags. It documents `--version` as a standalone flag. The request-specific `--live`, `--stripe-account`, and `--stripe-version` switches are described under their respective commands (lines 458–502, 1236–1249).

- [[raw/stripe-cli-flags-2026-11-07]] — Exact website global flags and completion scope.

## Documentation lookup

`stripe docs` reads a documentation path. `docs api` resolves resource names, HTTP method and path, or event names, while `docs search` takes a text query. `--no-pager` and `--non-interactive` use stdout (lines 504–599).

- [[raw/stripe-cli-docs-2026-11-07]] — Exact website terminal documentation browsing command and display modes.

- [[raw/stripe-cli-docs-api-2026-11-07]] — Exact website terminal API documentation lookup reference.

- [[raw/stripe-cli-docs-search-2026-11-07]] — Exact website terminal documentation keyword and phrase search.

## Logs tail

`logs tail` streams sandbox API request logs only. Among distinct filters a log entry must match each filter. Within a comma-separated value list it can match any value. The reference lists account/source, method, IP, path, request status, status-code and status-code-type filters, and JSON format (lines 606–703).

- [[raw/stripe-cli-logs-tail-2026-11-07]] — Exact website sandbox log tail command and filter rules.

## Webhook commands

- `listen` can forward local, thin and Connect events, and offers signing-secret output, endpoint-config loading, JSON, and account-default versus `--latest` API version selection. Sandbox is the request default unless `--live` is selected (lines 705–764).
- `trigger` makes Stripe API requests, creates the objects a fixture needs, and can cause extra related events. The supported-event list and fixture overrides are separate from the webhook event taxonomy (lines 793–988).
- `events resend` documents a 30-day age limit, an explicit destination using `--webhook-endpoint` and `--account` for a connected-account event sent to a Connect endpoint (lines 990–1031).

> [!warning] Contradiction
> Website lines 709–740 describe snapshot events by default and thin events selected explicitly with `--thin-events`. The separately retained [[stripe-cli#Version `1.51.0`: explicit webhook subscriptions and account switching]] describes bare listen subscribing to both channels and unified `--events` classifying version-prefixed names as thin. Neither description establishes which package a reader has installed.

- [[source-stripe-cli-webhooks#November 2026 Stripe CLI webhook commands]] — Dated website coverage of webhook listening, forwarding and resend.

- [[source-stripe-issuing-controls-real-time-authorizations-quickstart]] — November 2026 Stripe guide — Set up and manage real-time authorizations.

## Resources, HTTP commands and fixtures

Resource subcommands expose operations by object type. `get`, `post`, and `delete` send HTTP requests with their documented flags. The reference separately links the API reference for method, resource and parameter authority. Request mode and the selected account context are separate (lines 1087–1121, 1195–1249, 1390–1430, 1501–1541).

`fixtures` executes ordered JSON requests, references named earlier responses by dot path, and supports environment values and defaults. Its stated grammar uses `${...}`. The list-index illustration at line 1581 omits `$`; preserve the grammar and treat that printed example as inconsistent. An expected matching `expected_error_type` lets the fixture continue. A mismatched type fails it. The capture lists `--override`, `--add`, `--remove`, and `--skip` (lines 1566–1628).

- [[source-stripe-cli-resources-http-commands#November 2026 Stripe CLI resource and HTTP commands]] — Dated Stripe website reference for HTTP, resources and fixtures.

## Additional commands

`completion` documents Bash and ZSH completion for macOS and Linux. Additional commands include `terminal quickstart` for Verifone P400, feedback, help, version/update check, and `open` for documented browser shortcuts with a live Dashboard option (lines 423–456, 1683–1905).

- [[raw/stripe-cli-help-2026-11-07]] — Exact website CLI command help and flag discovery.

- [[raw/stripe-cli-terminal-quickstart-2026-11-07]] — Exact website Verifone P400 quickstart and command flag reference.

- [[raw/stripe-cli-version-2026-11-07]] — Exact website CLI version and update availability check.

## Stripe Projects

This developer-preview plugin provisions or links third-party services. Local state, encrypted vault cache, and plaintext environment files stay outside commits. Shared project state can be committed. Paid provisioning requires billing setup, while removing a service deprovisions and deletes it at the provider irreversibly. The reference distinguishes finding services from provisioning, local environment syncing from credential rotation, and sharing service definitions from sharing secrets (lines 1907–1946, 2026–2258, 2322–2437).

- [[source-stripe-cli-projects#November 2026 Stripe Projects developer preview]] — Dated Projects plugin commands, credential storage and provisioning boundaries.

## Stripe pay

This preview plugin supports same-currency USD, GBP and USDC transfers for eligible US and UK businesses. The sender needs a funded Stripe Treasury financial account and the recipient needs a Treasury financial account or payout-enabled bank account linked to their Stripe profile. Verify the active account and use an exact recipient handle or profile network ID. The documentation instructs users to choose the exact recipient if candidates must be located (lines 2449–2457).

In agent mode, review with the user the returned source financial account, recipient, amount, currency, fee, delivery timing, internal note and memo. The reference requires user confirmation before adding `--yes` and passing the exact reviewed source account, recipient, amount and currency (lines 2462–2479).

- `approval_url` with `next_step.command` is resumable. Wait for the user to confirm approval, then use the returned command exactly. A resume checks once. If still pending, return the link and wait. Resumable requests expire after five minutes. An expired or rejected request sends no transfer. Do not reuse its approval ID, and restart review only if the user explicitly asks to start over.
- `approvals_dashboard_url` without `next_step` means Stripe sends automatically after approval, with no rerun or polling.
- `--dry-run`, including its confirmed variant, validates the workflow without sending money or creating a profile, recipient, approval request, or outbound payment (lines 2481–2488, 2514–2527).

- [[raw/stripe-cli-pay-2026-11-07]] — Exact website Stripe pay preview and pre-send workflow reference.

- [[raw/stripe-cli-pay-send-transfer-2026-11-07]] — Exact website pay command reference for review, approval and dry-run distinctions.

## Stripe Tools

The public-preview Tools plugin requires Stripe CLI 1.43.5 or later in this capture. It looks up account operations by keyword and exposes each operation as a direct subcommand with named flags. `--body` accepts a JSON object and named flags override matching JSON values. Requests default to a sandbox. Use `--live` for a live operation, as shown in the captured branding mutation example (lines 2623–2652, 2715–2726). The Atlas pointer covers draft preparation with document review, payment, signature and submission in the Dashboard. See [[source-stripe-atlas-agents#CLI tools plugin and resume]] (lines 2579–2652).

- [[raw/stripe-cli-tools-2026-11-07]] — Exact website public-preview Tools plugin, scope and version gate.

- [[raw/stripe-cli-tools-operations-2026-11-07]] — Exact website Tools operation command, structured output and mode reference.

- [[raw/stripe-cli-tools-search-2026-11-07]] — Exact website Tools operation search by keyword or description.

## Further information

The reference describes a Docker image with key/device settings and a volume requirement for login persistence. The website describes default-on telemetry for command-use, errors, timing, platform/CLI version and detected agent-name metadata, and excludes credentials, Stripe account data, personal information, code and paths, command arguments, and flag values from that description (lines 2751–2771). The separately retained [[source-github-stripe-cli#Telemetry in `1.50.0`|1.50.0 implementation summary]] lists selected flags and merchant/account context as telemetry metadata. The two sources do not establish the contents of the selected flags or equate context metadata with arbitrary Stripe account data. Use `STRIPE_CLI_TELEMETRY_OPTOUT=1` or `true` to disable it. Stripe identifies the repository's license as Apache 2.0 (lines 2736–2797).

- [[raw/stripe-cli-docker-2026-11-07]] — Exact website container persistence and CLI authentication reference.

- [[raw/stripe-cli-further-information-2026-11-07]] — Exact website Docker, telemetry and license reference.

- [[raw/stripe-cli-license-2026-11-07]] — Exact website Stripe CLI license and repository ownership reference.

- [[raw/stripe-cli-telemetry-2026-11-07]] — Exact website telemetry categories, exclusion and opt-out reference.

## Related Pages

- [[stripe]] and [[stripe-cli#Checkout-Relevant Workflows]] — provider and CLI integration workflows.
- [[stripe-cli#Evidence Boundaries]], [[source-github-stripe-cli]], and [[changelog-github-stripe-cli]] — separately versioned package history and retained implementation scope.
- [[source-stripe-agents-plugin]] — November agent setup guide.
- [[source-stripe-atlas-agents#CLI tools plugin and resume]] — dedicated Atlas draft workflow.

## Raw Sources

- [[raw/stripe-cli-2026-12-29|December 29, 2026 · Stripe CLI reference]]

- [[raw/stripe-cli-2026-11-07|Stripe CLI command reference, 2026-11-07]]

## Related raw API references

- [[raw/stripe-stripe-cli-2026-11-07|stripe-cli · 2026-11-07]] — Stripe CLI installation, agent setup, sandbox creation without initial account setup, and command reference
