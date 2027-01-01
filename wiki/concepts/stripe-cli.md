---
title: "Stripe CLI"
type: concept
category: technology
tags: [stripe, developer-tools, cli, webhooks, fixtures, api-testing]
---

## Definition

Stripe CLI is Stripe's command-line developer tool for building, testing, and operating Stripe integrations. At the retained `stripe-cli@1.50.0` baseline, it combines direct Stripe API requests, API-resource commands, fixture execution, synthetic event triggers, webhook listening and local forwarding, request-log streaming, and account/context authentication.

- [[source-stripe-atlas-agents]] — Stripe Atlas application preparation with agent tooling and Dashboard completion.

- [[raw/stripe-cli-docs-search-2026-11-07]] — Exact website terminal documentation keyword and phrase search.

- [[raw/stripe-cli-projects-catalog-2026-11-07]] — Exact website Projects catalog provider lookup and structured output.

- [[raw/stripe-cli-projects-env-2026-11-07]] — Exact website Projects environment command and credential sync guidance.

- [[raw/stripe-cli-projects-link-2026-11-07]] — Exact website Projects linking of an existing provider account.

- [[raw/stripe-cli-projects-pull-2026-11-07]] — Exact website Projects pull and local checkout requirements.

## Checkout-Relevant Workflows

- [[source-stripe-cli-pay#December 29, 2026 · Plugin: Stripe pay|Plugin: Stripe pay]] — December 29, 2026 Stripe CLI pay plugin guide covering financial-account transfer priority, Checkout fallback and dry-run review without approval submission.
- [[source-stripe-cli-projects-upgrade#December 29, 2026 · projects upgrade|projects upgrade]] — December 29, 2026 Stripe CLI `projects upgrade` reference for service identifiers, plan selection and billing confirmation.

- **Webhook development:** `stripe listen` receives events through Stripe's WebSocket service and can forward standard, thin, and Connect events to local endpoints. It can filter event types, emit JSON, load configured webhook endpoints, and print the local signing secret.
- **Event simulation:** `stripe trigger` runs embedded JSON fixtures that issue API requests needed to produce an event. Unsupported events require a real API or Dashboard action, or a custom fixture.
- **Fixture-driven setup:** `stripe fixtures` executes ordered requests from a JSON file. Steps can reference earlier responses and environment variables and can be skipped, overridden, added to, or stripped of parameters.
- **Direct API access:** generic `get`, `post`, and `delete` commands support Stripe API paths. Request controls include data, expansion, idempotency keys, API version, connected-account/context headers, pagination, and dry-run output.
- **Authentication and contexts:** the CLI supports API keys, browser login, non-interactive/device OAuth, stored profiles, and account or sandbox context switching. Test mode is the default for relevant commands; live behavior requires explicit credentials and mode selection.

[[source-stripe-api-versioning#Release cadence and client defaults|Stripe API Versioning by Client]] describes the CLI account default and `stripe-version` override. The dated [[source-stripe-api-v2-overview#Summary|API v2 overview]] separately describes an automatically included version and version changes with CLI upgrades. Check release- and command-specific evidence for the effective default.

- [[source-stripe-cli-reference#November 2026 Stripe CLI command reference|November 2026 Stripe CLI command reference]] — Use the dated provider command reference for context, API log tailing, webhook testing, fixture execution and resource requests.
- [[source-stripe-cli-login#November 2026 Stripe CLI login|November 2026 Stripe CLI login]] — Consult the dated CLI login guide for the version-gated access requirement, individual browser pairing and non-interactive handoff.
- [[source-stripe-cli-resources-http-commands#November 2026 Stripe CLI resource and HTTP commands|November 2026 Stripe CLI resource and HTTP commands]] — See the dated website resource, HTTP and fixture command reference for command flags, named fixture responses and expected-error matching.
- [[source-stripe-cli-webhooks#November 2026 Stripe CLI webhook commands|November 2026 Stripe CLI webhook commands]] — See the dated CLI webhook reference for sandbox log filter composition, listener secret scope, trigger side effects, and resend age, destination and Connect routing.

- [[raw/stripe-cli-completion-2026-11-07]] — Exact website shell completion and activation choices.

- [[raw/stripe-cli-delete-2026-11-07]] — Exact website HTTP DELETE reference and explicit request modes.

- [[raw/stripe-cli-docker-2026-11-07]] — Exact website container persistence and CLI authentication reference.

- [[raw/stripe-cli-docs-2026-11-07]] — Exact website terminal documentation browsing command and display modes.

- [[raw/stripe-cli-events-resend-2026-11-07]] — Exact website event resend reference and age, endpoint and account conditions.

- [[raw/stripe-cli-fixtures-2026-11-07]] — Exact duplicate body of the fixture section in the dated HTTP command reference.

- [[raw/stripe-cli-flags-2026-11-07]] — Exact website global flags and completion scope.

- [[raw/stripe-cli-get-2026-11-07]] — Exact website HTTP GET reference and parameter examples.

- [[raw/stripe-cli-listen-2026-11-07]] — Exact website listener reference, with defaults dated to this capture.

- [[raw/stripe-cli-login-list-2026-11-07]] — Exact website authorized account and sandbox contexts listing.

- [[raw/stripe-cli-logout-2026-11-07]] — Exact website logout reference and profile/session scope.

- [[raw/stripe-cli-logs-tail-2026-11-07]] — Exact website sandbox log tail command and filter rules.

- [[raw/stripe-cli-pay-2026-11-07]] — Exact website Stripe pay preview and pre-send workflow reference.

- [[raw/stripe-cli-pay-send-transfer-2026-11-07]] — Exact website pay command reference for review, approval and dry-run distinctions.

- [[raw/stripe-cli-post-2026-11-07]] — Exact website HTTP POST command, request fields and mode controls.

- [[raw/stripe-cli-projects-add-2026-11-07]] — Exact website Projects provisioning command and interactive boundaries.

- [[raw/stripe-cli-projects-llm-context-2026-11-07]] — Exact website Projects context-file generation and environment variable names.

- [[raw/stripe-cli-projects-open-2026-11-07]] — Exact website Projects provider Dashboard shortcut.

- [[raw/stripe-cli-projects-share-2026-11-07]] — Exact website Projects stack sharing with credential-free URLs.

- [[raw/stripe-cli-projects-upgrade-2026-11-07]] — Exact website Projects plan upgrade and billing confirmation reference.

- [[raw/stripe-cli-reauth-2026-11-07]] — Exact website authorization refresh and existing session reference.

- [[raw/stripe-cli-resources-2026-11-07]] — Exact website resource command guide and discoverability.

- [[raw/stripe-cli-sandbox-2026-11-07]] — Exact website sandbox command and temporary claim reference.

- [[raw/stripe-cli-switch-2026-11-07]] — Exact website account context switching and explicit modes.

- [[raw/stripe-cli-trigger-2026-11-07]] — Exact website trigger command and fixture side-effect reference.

## Evidence Boundaries

- Embedded trigger fixtures are executable examples for test setup, not the canonical definition of an API object's lifecycle or merchant eligibility.
- CLI success does not replace webhook signature verification, idempotent fulfillment, or server-side reconciliation.
- The retained source history covers `stripe-cli@1.50.0` through `1.55.15`; claims remain version-qualified in the cumulative source and changelog.
- Version `1.50.0` adds agent host and self-reported agent identifiers to telemetry. Users can opt out through `STRIPE_CLI_TELEMETRY_OPTOUT` or `DO_NOT_TRACK`.

- [[source-stripe-cli-reference#November 2026 Stripe CLI command reference|November 2026 Stripe CLI command reference]] — Compare the provider capture with independently versioned CLI package evidence for existing-session login and listener defaults.

- [[raw/stripe-cli-additional-commands-2026-11-07]] — Exact website index for additional CLI commands.

- [[raw/stripe-cli-further-information-2026-11-07]] — Exact website Docker, telemetry and license reference.

- [[raw/stripe-cli-telemetry-2026-11-07]] — Exact website telemetry categories, exclusion and opt-out reference.

## Authentication and Tooling Changes in `1.50.1`

- OAuth access-service destinations accept only the exact production or QA origin. Access-service requests no longer follow redirects, and device/reauthentication browser URLs require HTTPS and a matching trusted host. This is CLI credential protection, not a merchant checkout capability.
- `stripe login --new-session` attempts to revoke the previous OAuth refresh token before starting another login. A revocation failure warns and continues; successful revocation is not guaranteed.
- Mode-tolerant plugin credential resolution becomes a shared profile helper; the plugin metadata/list fallback existed in `1.50.0`. Payment requests and webhook listening still enforce their mode controls.
- Telemetry additionally retains `agent_host_raw`; error origins gain explicit categories. Internal-development WebSocket routing distinguishes Unix-socket dev hosts from public hosts sent through an HTTP CONNECT proxy.
- Release notes announce a feedback command and a credential-resolution plugin RPC, but their implementation is outside the retained capsule. Deep questions need exact-SHA supplemental evidence, not assumptions from the announcements. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

- [[raw/stripe-cli-feedback-2026-11-07]] — Exact website CLI issue and feedback channels.

- [[source-stripe-cli-login#November 2026 Stripe CLI login]] — Dated browser login and non-interactive authentication flow.

## Profile and Reauthorization Changes in `1.50.2`

`stripe config --remove-profile <name>` adds confirmation-protected removal, including legacy dotted profile names; non-interactive callers must pass `--confirm`. Reserved machine-wide configuration keys cannot be removed as profiles. Dotted active profiles warn once per process and should be migrated to a non-dotted name.

Reauthorization now polls authorized accounts every three seconds for up to ten minutes and prints an updated context summary when the account ID/name/mode signature changes. This is not a dedicated completion signal: unchanged authorization can time out, and timeout/cancellation return without an error. Display wording changes from test to sandbox, without changing the underlying API `test` value or stable key fields. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

Version `1.50.3` announces a `ResolveCredentialsForAnyMode` plugin RPC. Its handler and protocol are outside the capsule; this announcement does not establish its detailed contract. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

- [[raw/stripe-cli-config-2026-11-07]] — Exact website CLI configuration keys and project/profile behavior.

- [[raw/stripe-cli-reauth-2026-11-07]] — Exact website authorization refresh and existing session reference.

## Version `1.50.4`: OAuth Identity Output

OAuth `whoami` fetches authorized accounts and optional user/role information. In this version the OAuth branch bypasses the JSON formatter; account-fetch errors fail, optional identity-fetch errors do not. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.50.5`: Login Prompt and Agent Announcements

The OAuth login prompt puts the authorization URL before the verification code. The retained change is presentation-only, not a new token flow. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.50.6`: OAuth JSON and Refresh Metadata

OAuth whoami now supports JSON, using authorized_accounts and optional account/mode/email/role/Unix expiry fields rather than the API-key schema. OAuth refresh preserves existing profile identity metadata. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

Version `1.50.6` fixes the historical OAuth JSON omission above, but its OAuth JSON omits API-key fields and still makes network requests despite the help wording. The warning is not a claim that JSON remains unsupported.

> [!warning] Contradiction
> In `1.50.4`, whoami help promises no API calls and stable JSON, but its OAuth path fetches accounts/user information and prints text even with `--format json`. The API-key branch remains separate. See [[source-github-stripe-cli]].

## Version `1.50.7`: config v2 migration and base-URL hardening

This release adds a config-v2 migration library and dual-layout profile reads/writes, preserves flat OS-keyring identities, rejects new empty/dotted profile names, and validates parsed base-URL hosts. OAuth context selection now returns an explicit result. Automatic migration/plugin compatibility are outside the capsule; consult version-specific evidence rather than assuming every command migrates the file. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.50.8`: plugin minimum-core-version errors

The metadata request layer recognizes HTTP 400 with plugin_requires_newer_cli and extracts an optional min_core_version. Release notes announce installation enforcement; installer, upgrade and version-comparison implementations are excluded, so their exact behavior needs supplemental evidence. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.50.9`: installation telemetry and docs announcements

Telemetry delegates installation-method detection to installmethod.Detect. Notes also announce docs context/mode header forwarding, restored docs pre-run/telemetry and upgrade-command guidance, but those implementations are excluded; exact routing/detection details are not established. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.50.10`: agent usage-report announcement

This release announces stripe agent report_usage. The retained capsule is hash-identical to 1.50.9; the command implementation is excluded, so its payload, authorization, opt-out and transport behavior are not established. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.50.11`: login reauthorization and device completion

Existing valid OAuth sessions now make stripe login initiate reauthorization, not merely print existing identity. Non-interactive reauthorization returns browser_url and next_step = stripe login --complete-reauth, with no verification_code. Completion uses account ID/name/mode changes and can return nil on timeout/cancel or print current contexts without a saved baseline, so process success is not confirmation. Device login shares a poll/save helper and detaches cancellation after token issuance. Default generated API headers advance to 2026-08-26.dahlia / .preview; preview event names and uninstall guidance are version-qualified. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

- [[raw/stripe-cli-uninstall-2026-11-07]] — Exact website uninstall guidance and package-manager boundary.

## Version `1.51.0`: explicit webhook subscriptions and account switching

Webhook forwarding now needs explicit event selection; --events '*' is rejected, while bare listen subscribes to snapshot and thin channels. Unified --events classifies version-prefixed names as thin; snapshot/thin payloads cannot share the corresponding forwarding destination. --events-from filters self/connected accounts. Deprecated thin flags still work. stripe switch supports account_id/display_name/mode JSON and retains switch context as a hidden alias. OAuth whoami refreshes near-expiry tokens and removes historical no-network/universal-schema help claims. These are CLI tooling changes, not new checkout methods. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.51.1`: resumable device login and config collision fixes

Device-login helpers can discover/resume a valid pending code and check once without a polling loop; CLI non-interactive login still mints fresh. Poll caller cancellation preserves pending state before its persisted deadline, but other failures can clear it. New issued_at makes older pending files expire locally. Config migration recognizes reserved-name profile collisions; new-file stamping is a library capability, not proof of automatic invocation. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.52.0`: automatic CLI update wiring and plugin rollout metadata

Release notes announce automatic updates for install-script installations and Grok agent setup. Retained main wiring applies pending updates before command execution and defers a check until normal return; command-failure os.Exit bypasses that defer. The updater internals remain excluded. Plugin metadata removes machine_uuid, while auto_install stays present. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

- [[raw/stripe-cli-upgrade-2026-11-07]] — Exact website CLI upgrade path, supported install methods and automatic updates.

## Version `1.52.1`: custom request headers and Endive API defaults

Request commands add repeatable --request-header/-H with last-value-wins parsing. Custom headers follow generated auth/context/version/idempotency headers and can override them; verbose output and dry-run JSON can expose custom secrets. Defaults advance to 2026-09-30.endive / .preview. Plugin update decisions now use a backend default only when neither local override is set; this supersedes the earlier default-off behavior for these helpers. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.52.2`: OAuth Code Prefilling and Fixture Guidance

OAuth login prefers the server-provided verification_uri_complete URL, falling back to verification_uri; fresh interactive and non-interactive URLs are validated before use. Older valid pending sessions without the new field retain their fallback. Accounts v1 fixture creation failures gain guidance, but the message is not a verified diagnosis of account eligibility. Resource boolean normalization is wired at the root; its excluded helper requires supplemental evidence for detailed flag semantics. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.53.0`: Version Release-Notes Command Announcement

Release 1.53.0 announces `stripe version --notes`. All 120 retained files match 1.52.2; four upstream version-command/library/test paths are intentionally excluded. The announcement is note-backed, not an implementation audit; an empty retained diff does not mean an unchanged upstream repository. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.53.1`: Profile-Scoped OAuth Sessions

OAuth UAT, refresh token, active context and expiry use `base:profileName` keyring identities for non-default profiles; default/empty names keep legacy unscoped keys. Login, refresh, revocation and context callers use the selected profile. This avoids sharing these stored session slots across profiles, not a proof that all pending-login files or concurrent processes are isolated. Named profiles with no new scoped credentials may need a fresh login; no legacy-to-named session copy is established. `whoami` now propagates active-context read errors, and banners avoid stale account names. RPC event-resend path arguments gain `url.PathEscape`; generated resource-path escaping is also announced, but its implementation is excluded. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.54.0`: Path Validation and Context Helpers

Shared path formatting now rejects empty, `.` and `..` segments before escaping; event-resend RPC returns InvalidArgument on formatter failure. This is stronger than 1.53.1 escaping alone, not validation of every arbitrary raw HTTP URL. OAuth account listing paginates with limit 100/starting_after and rejects an empty page that claims more results. A separate `ReauthImmediately` helper can skip Enter; ordinary login still calls `Reauth`. New workspace/playground request helpers and plugin `min_plugin_versions` metadata do not prove full sandbox-management or dependency-install behavior. Sandbox command publication and Windows version selection remain upstream announcements with excluded implementations. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.54.1`: Version-Check Announcement

Upstream notes announce checking for new CLI versions at most daily and an environment-variable opt-out. All 123 retained files match 1.54.0; version/sandbox helpers are excluded. The variable name, timing/cache semantics and relationship to automatic binary updates are not established by this evidence. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.55.0`: Plugin Cleanup and HTTP-Outcome Telemetry

Root execution registers SIGINT/SIGTERM handling that calls plugin cleanup then exits 1. It does not establish cleanup for SIGKILL, every crash or every descendant; plugin implementation remains excluded. API-response telemetry gains bounded `http_outcome` categories on a copied request-local metadata object, not raw status numbers or payment-result classification. `RequestError.HTTPStatusCode()` exposes the stored status to callers; excluded reporting code prevents a full error-telemetry audit. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.55.1`: Multipart Upload Encoding

The shared multipart helper now merges additional generated-flag parameters, emits `expand[]`, sends file basenames and checks copy/close/field/boundary errors. Dry-run media type can be multipart even on a V2 path, but dry run neither opens upload files nor proves a successful upload. Bodies remain buffered in memory; generated endpoint/media-type selection is excluded evidence. Existing custom-header disclosure and OAuth retry caveats remain. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.55.2`: Release Packaging Announcements

Notes announce forwarding macOS signing secrets to GoReleaser and failing install.sh when no SHA-256 tool is available. All 123 retained files match 1.55.1; the workflow and installer are excluded. This does not establish signature/notarization validity, secret contents, or the installer's verification order and coverage. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.55.3`: Account Grouping and Stale Contexts

OAuth text lists and the interactive switch selector group sandboxes beneath authorized parent accounts; legacy combined accounts put live mode first with a nested Test mode row. Parent lookup uses the active OAK context and POST context_statuses in batches of 100. Lookup failure falls back to a plain text list; unresolved parents leave standalone rows. The JSON accounts array stays flat.

OAuth whoami adds optional `authorized`: false means the stored account/mode is absent from the authorized list, not a diagnosis of deletion versus revoked access. No active context omits the field; an empty modes list is treated as test-only for this check. False alone does not make whoami fail or automatically switch context; scripts must inspect it. Refresh now clears profile OAuth credentials on invalid_scope as well as invalid_grant and requires re-login, with cleanup errors ignored rather than an atomic-removal guarantee. Newly announced Issuing, charge/refund and customer tax-ID triggers have excluded recipe implementations. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.55.4`: Network Business Profile and Endive Defaults

Authenticated whoami adds optional Network Business Profile output; the CLI updates its Endive API-version defaults and expands event allowlists. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.55.6`: Unchanged Retained Capsule

All 126 retained files match 1.55.4; the notes contain no substantive release entries. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.55.7`: Release Approval and Telemetry Initialization

Release notes announce release approval for checksum signing and automatic updates; retained code avoids writing the default URL back to the shared telemetry client. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.55.8`: Installer Verification and Dependency Updates

Release notes announce signed-checksum verification in CLI installers; retained Go source updates dependencies and the fixture merge import. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.55.9`: Go and macOS Compatibility, Fixture Destinations

The module declares Go 1.27.3; release notes announce macOS 13 Ventura or later. Script installs are recommended for automatic updates, and fixture-supplied API destinations are restricted. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.55.10`: Config Permissions and OAuth Polling

POSIX config reads continue with a warning if permission repair fails; writes refuse an unsafe destination. OAuth device polling starts at two seconds and backs off on slow_down. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.55.11`: Fixture Credential and Scope Guardrails

Fixture runs now validate protected headers before making requests. Sandbox display and quota changes are release-note only. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.55.12`: Built-in Databases Command Removal

Removes built-in stripe databases registration; the plugin metadata helper can optionally fall back to public metadata on an expired key. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.55.13`: Directory and Plugin Guidance

Notes announce clearer Directory installation guidance and plugin-cache messaging, plus directory as a feedback area. No retained files changed. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.55.14`: Invocation Telemetry Snapshot

Command-invocation telemetry copies metadata before sending asynchronously; the npm publishing environment change is notes-only. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Version `1.55.15`: Stricter Fixture Reference Validation

Protected fixture references now require an earlier uniquely named step; Authorization is limited to the session-token field. Notes announce plugin AutoMTLS and system-executable agent setup. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

## Related
> [!warning] Contradiction
> The earlier source summary bounded OAuth request refresh to one retry. The baseline, prior and `1.51.0` retained request implementation recurses without an explicit one-retry guard for repeated eligible unauthorized responses. This is a corrected evidence interpretation, not a newly introduced release behavior or a safe replay guarantee. The `1.51.0` whoami help separately resolves the historical no-network/universal-schema wording mismatch. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

> [!warning] Contradiction
> The `1.50.11` reauthorization helper comment refers to scope changes, but its completion signature compares account ID, name and modes only. A scope-only change may not be detected. This is separate from the historical `whoami` help mismatch. See [[source-github-stripe-cli]].


- Company: [[stripe]]
- Source: [[source-github-stripe-cli]]
- History: [[changelog-github-stripe-cli]]

- [[source-stripe-agents-plugin]] — November 7, 2026 Stripe documentation for installing agent plugins with `stripe agent setup`.

[[source-stripe-atlas-agents#CLI tools plugin and resume]] describes the Atlas CLI draft workflow and live-mode resume, with final submission in the Dashboard.

- [[source-stripe-cli-projects#November 2026 Stripe Projects developer preview|November 2026 Stripe Projects developer preview]] — Consult the dated developer-preview Projects reference for workspace state, secret locations, provider provisioning and deletion, environments, paid tiers and sharing.

- [[raw/stripe-cli-config-2026-11-07]] — Exact website CLI configuration keys and project/profile behavior.

- [[raw/stripe-cli-docs-api-2026-11-07]] — Exact website terminal API documentation lookup reference.

- [[raw/stripe-cli-help-2026-11-07]] — Exact website CLI command help and flag discovery.

- [[raw/stripe-cli-install-2026-11-07]] — Exact website CLI installation guidance and official installer reference.

- [[raw/stripe-cli-license-2026-11-07]] — Exact website Stripe CLI license and repository ownership reference.

- [[raw/stripe-cli-open-2026-11-07]] — Exact website shortcut catalogue and browser navigation.

- [[raw/stripe-cli-projects-billing-2026-11-07]] — Exact website Stripe Projects billing, provider limits and paid plans.

- [[raw/stripe-cli-projects-import-2026-11-07]] — Exact website Projects stack import into an existing project.

- [[raw/stripe-cli-projects-init-2026-11-07]] — Exact website Projects initialization and local credential file boundaries.

- [[raw/stripe-cli-projects-list-2026-11-07]] — Exact website Stripe Projects listing and project ID lookup.

- [[raw/stripe-cli-projects-remove-2026-11-07]] — Exact website Projects removal command and deprovisioning boundary.

- [[raw/stripe-cli-projects-rotate-2026-11-07]] — Exact website Projects credential rotation and local refresh.

- [[raw/stripe-cli-projects-search-2026-11-07]] — Exact website reference for a service-catalog keyword lookup.

- [[raw/stripe-cli-projects-spend-2026-11-07]] — Exact website Stripe Projects spending history and provider breakdown.

- [[raw/stripe-cli-projects-status-2026-11-07]] — Exact website Projects status, providers and plan-tier output.

- [[raw/stripe-cli-terminal-quickstart-2026-11-07]] — Exact website Verifone P400 quickstart and command flag reference.

- [[raw/stripe-cli-tools-2026-11-07]] — Exact website public-preview Tools plugin, scope and version gate.

- [[raw/stripe-cli-tools-operations-2026-11-07]] — Exact website Tools operation command, structured output and mode reference.

- [[raw/stripe-cli-tools-search-2026-11-07]] — Exact website Tools operation search by keyword or description.

- [[raw/stripe-cli-version-2026-11-07]] — Exact website CLI version and update availability check.

## December 2026 documentation

- [[source-stripe-cli-additional-commands#December 29, 2026 · Additional commands|Additional commands]] — December 2026 Stripe CLI additional commands guide covering `stripe open` Dashboard sandbox selection, live mode, revised shortcuts, updates and Terminal quickstart removal.
- [[source-stripe-cli-agent-setup#December 29, 2026 · agent setup|agent setup]] — December 29, 2026 Stripe CLI `agent setup` reference for client selection, tooling installation and previewing planned actions.
- [[source-stripe-cli-api-keys#December 29, 2026 · Authenticate with API keys|Authenticate with API keys]] — December 29, 2026 Stripe CLI guide to retrieving a regular sandbox secret key from the Dashboard and applying credential overrides.
- [[source-stripe-cli-completion#December 29, 2026 · completion|completion]] — December 29, 2026 Stripe CLI guide to `stripe completion` for Bash, fish and zsh on macOS and Linux, including shell selection and profile setup.
- [[source-stripe-cli-feedback#December 29, 2026 · feedback|feedback]] — December 2026 Stripe CLI `stripe feedback` reference for authenticated product feedback, required flags, interactive prompts and support limitations.
- [[source-stripe-cli-flags#December 29, 2026 · Global Flags|Global Flags]] — December 29, 2026 Stripe CLI global flags reference covering `stripe provision` JSON configuration, log levels and standalone version output.
- [[source-stripe-cli-install#December 29, 2026 · Install the Stripe CLI|Install the Stripe CLI]] — December 2026 Stripe CLI installation guide covering operating-system scripts, the new terminal session and update responsibilities by installation method.
- [[source-stripe-cli-open#December 29, 2026 · open|open]] — December 29, 2026 Stripe CLI `open` reference for browser shortcuts, Dashboard sandbox selection and live mode.
- [[source-stripe-cli-pay-send-transfer#December 29, 2026 · pay|pay]] — December 29, 2026 Stripe CLI `pay` command reference for financial-account transfer review, approval and recipient-only Checkout fallback.
- [[source-stripe-cli-projects-llm-context#December 29, 2026 · projects llm-context|projects llm-context]] — December 29, 2026 Stripe CLI `projects llm-context` reference for active-provider guidance URLs, local agent skill files and guidance flags.
- [[source-stripe-cli-sandbox#December 29, 2026 · sandbox|sandbox]] — December 29, 2026 Stripe CLI sandbox command reference for creation by credential state, non-interactive authorization and claiming temporary sandboxes.
- [[source-stripe-cli-telemetry#December 29, 2026 · Telemetry|Telemetry]] — December 29, 2026 Stripe CLI telemetry guide covering collected identifiers, command inputs, diagnostic reports, privacy exclusions and opt-out settings.
- [[source-stripe-cli-trigger#December 29, 2026 · trigger|trigger]] — December 29, 2026 Stripe CLI `trigger` reference for local webhook testing, fixture step names and failures after skipping dependencies.
- [[source-stripe-cli-uninstall#December 29, 2026 · Uninstall the Stripe CLI|Uninstall the Stripe CLI]] — December 29, 2026 Stripe CLI uninstall guide for macOS, Linux and Windows, including custom installation and configuration paths.

- [[source-stripe-cli-update#December 29, 2026 · Update the Stripe CLI|Update the Stripe CLI]] — Stripe CLI update guide covering automatic patch and minor updates for recommended installations, the STRIPE_NO_AUTO_UPDATE opt-out and platform-specific options for alternate installations.

- [[source-stripe-cli-reference#December 29, 2026 · Stripe CLI reference|Stripe CLI reference]] — December 2026 Stripe CLI reference for sandbox creation, webhook forwarding and Connect resends, API testing, Stripe pay review, Terminal command removal and telemetry.
- [[source-stripe-api-v2-overview#December 29, 2026 · API v2 overview|API v2 overview]] — December 2026 API v2 overview covering CLI version handling, direct requests, v1 and v2 replay rules and thin-event scope.

- [[source-stripe-cli-webhooks#December 29, 2026 · Webhook commands|Webhook commands]] — December 2026 Stripe CLI webhook command reference for snapshot and thin event forwarding, fixture triggers and Connect resends.
- [[source-stripe-cli-resources-http-commands#December 29, 2026 · API resources and HTTP commands|API resources and HTTP commands]] — Stripe CLI website reference for resource and HTTP commands, subscription cancellation prompts and JSON fixture dependencies.
