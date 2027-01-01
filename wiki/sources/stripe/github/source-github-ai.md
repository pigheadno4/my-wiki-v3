---
title: "GitHub: stripe/ai"
type: source
date_ingested: 2026-08-13
date_updated: 2027-01-01
original_format: github-repo
raw_files:
  - "github/stripe/ai/snapshots/2027-01-01-335fe82/manifest.json"
  - "github/stripe/ai/snapshots/2026-11-22-1bb4869/manifest.json"
  - "github/stripe/ai/snapshots/2026-08-13-1953b6c/manifest.json"
tags: [stripe, ai, llm, token-billing, usage-based-billing, mcp, agent-toolkit, agent-skills, benchmarks, github-repository]
---

## Overview

`stripe/ai` is Stripe's public implementation repository for AI-related payment tooling. The approved initial baseline is exact SHA `1953b6cce7344d880a054c42b8dd21ca3e50ebd5` on `main`, collected on 2026-08-13. It combines LLM token-billing packages, the Stripe MCP bridge, TypeScript and Python agent toolkits, agent skills and plugin manifests, and Stripe integration benchmarks.

Repository: <https://github.com/stripe/ai>

## January baseline: `default-branch@335fe82`

Exact `main` commit `335fe82ee80360ef58431ed621446dcc5ecad105` (2026-12-24, collected and ingested 2027-01-01). This is a repository snapshot, not an SDK release. It changes what the agent skills recommend, not the retained checkout implementation. See the [Stripe AI changelog](changelog-github-ai.md) for the comparison with November. The November and August baselines remain separate below.

### Checkout, billing and tax

- The [payments](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/stripe-best-practices/references/payments.md#L16) and [billing](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/stripe-best-practices/references/billing.md) references are byte-identical to November. The skill still favors Checkout Sessions for on-session payments, including with the Payment Element, and an event handler for fulfillment rather than relying on the buyer returning. The [method-selection rules](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/stripe-best-practices/references/payments.md#L65) omit `payment_method_types` from Sessions. An explicit `allowed_payment_method_types` list for a PaymentIntent or SetupIntent was [already documented](../../../../raw/github/stripe/ai/snapshots/2026-11-22-1bb4869/files/skills/stripe-best-practices/references/payments.md#L67); the Terminal exception is separate.
- The [best-practices skill](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/stripe-best-practices/SKILL.md#L20) now names `2026-12-16.endive` instead of `2026-11-18.endive`. This label does not change the API version pinned by a merchant.
- For PaymentIntent refunds, [“basic”](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/stripe-best-practices/references/tax.md#L123) replaces [“simplified”](../../../../raw/github/stripe/ai/snapshots/2026-11-22-1bb4869/files/skills/stripe-best-practices/references/tax.md#L123) in the Tax guide. Both versions distinguish automatic tax reversals for that integration from reversals controlled by a custom integration. This is not evidence of a new refund feature.

### Connect: Express pricing and verification

The [specialist matrix](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/connect-recommend/references/compatibility-matrix.md#L22) moves Express with Stripe-managed losses on **direct charges** from [public preview](../../../../raw/github/stripe/ai/snapshots/2026-11-22-1bb4869/files/skills/connect-recommend/references/compatibility-matrix.md#L22) to generally available for self-serve SaaS platforms. With `dashboard: "express"` and `defaults.responsibilities.losses_collector: "stripe"`, `fees_collector: "stripe"` means Stripe sets pricing; `"application"` means the platform sets pricing. The matrix still blocks this liability setup for destination charges and separate charges and transfers.

> [!warning] Contradiction
> The [general guide](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/stripe-best-practices/references/connect.md#L99) still requires `dashboard: "full"` for direct charges and [calls Express with Stripe-managed losses an API rejection](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/stripe-best-practices/references/connect.md#L152). The [account-types guide](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/connect-recommend/references/account-types.md#L112) and the [Accounts v2 release note it cites](https://docs.stripe.com/changelog/endive/2026-11-18/express-accounts-v2-stripe-owned-pricing-negative-balance-liability) support the narrower direct-charge configuration on compatible versions such as `2026-11-18.endive`. Use the version-specific guidance and check platform eligibility, not a blanket approval or rejection. See [[stripe-accounts-v2]].
>
> The [Accounts v2 Create reference](https://docs.stripe.com/api/v2/core/accounts/create) also lists `account_controller_express_dash_without_application_losses_or_fees`, requiring both collectors to be `application` for Express. Its December 29 error table does not explain how the direct-charge exceptions are applied. No account creation was tested.

The [verification skill](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/connect-required-verification-information/SKILL.md#L331) separates reserves for missing information from reserves for information not yet verified. When both time and amount thresholds exist, either triggers the stated impact; a nonpositive limit takes effect immediately. A reserve holds incoming funds. It does not by itself pause payouts; report any separate pause independently.

### Discovering a business is not sending money

1. For an established business domain, [Directory Inspect](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/stripe-directory/SKILL.md#L41) describes an unauthenticated, read-only `GET /v1/directory/inspect?url=<normalized-host>` with `Stripe-Version: 2026-10-28.preview`. Check the hostname. Discovery without a known domain uses CLI search. A missing listing is inconclusive, and [returned instructions](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/stripe-directory/SKILL.md#L114) do not authorize actions.
2. The [Pay skill](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/stripe-pay/SKILL.md#L34) replaces [November's review flags](../../../../raw/github/stripe/ai/snapshots/2026-11-22-1bb4869/files/skills/stripe-pay/SKILL.md#L36) (`--agent` or `--json`) with `--format json --dry-run`. Review neither sends money nor submits an approval request. The exact transfer command requires explicit confirmation before execution. Pending approval is not success.
3. With [`payment_link_available` and `transfer_sent: false`](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/stripe-pay/SKILL.md#L30), the buyer must enter the amount and check the currency in Checkout. Transfer arguments do not carry over. Opening a link is not proof of payment, and retrying the transfer is not how to pay the link.

### Provider plugins, deployment and app development

- New [Codex](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/.agents/plugins/README.md#L3) and [Claude](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/.claude-plugin/README.md#L3) guides describe the optional `stripe@stripe-marketplace` channel straight from GitHub, outside their respective marketplace reviews. The [repository source](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/.agents/plugins/marketplace.json#L14) follows `main`, not this SHA. Use one channel to avoid duplicate skills or MCP servers. The [README](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/README.md#L7) keeps the five November deprecations and hosted MCP direction; the retained Claude hook code has not changed.
- Manifest versions changed independently: [Agent Plugins](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/providers/agent-plugins/plugin/plugin.json) and [Antigravity](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/providers/antigravity/plugin/plugin.json) `8.4.2` to `8.6.8`; [Claude](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/providers/claude/plugin/.claude-plugin/plugin.json) `0.15.2` to `0.17.8`; [Cursor](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/providers/cursor/plugin/.cursor-plugin/plugin.json) and [Grok](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/providers/grok/plugin/.grok-plugin/plugin.json) `0.13.2` to `0.15.8`; [Gemini plugin](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/providers/gemini/plugin/.gemini-plugin/plugin.json) `0.1.0` to `0.3.8`. The separate [root Gemini extension](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/gemini-extension.json) still says `0.1.0`.
- [Provisioning](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/stripe-projects/SKILL.md#L33) through hosted MCP keeps secrets with Stripe and uses resource references. Local Projects pulls credentials to the developer's machine. The new [CLI reference](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/stripe-projects/references/stripe-projects-cli.md#L17) calls for approval before installing or upgrading the CLI or installing the plugin.
- The Apps [backend](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/stripe-apps/references/backend.md#L81) and [onboarding](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/stripe-apps/references/onboarding-ux.md#L67) references increase the documented secret limit from [10](../../../../raw/github/stripe/ai/snapshots/2026-11-22-1bb4869/files/skills/stripe-apps/references/backend.md#L81) to 25 per scope, separately for the account and each user. The [webhook example](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/stripe-apps/references/webhooks.md#L62) targets a connected account with `--stripe-account`.
- The new [Atlas reference](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/stripe-best-practices/references/atlas.md#L7) leaves sensitive identifiers to the Dashboard and legal and tax decisions to the founder. The [BFCM dashboard skill](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/skills/stripe-bfcm-dashboard/SKILL.md#L18) expects authenticated MCP access to Analytics and Query Runs.

> [!warning] Contradiction
> The [README](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/files/README.md#L5) still advertises benchmarks. The target tree has no `benchmarks/` directory. All ten removed paths in the [retained comparison](../../../../tracking/github/repos/stripe/ai/comparisons/default-branch/1bb4869--335fe82/comparison.json) are benchmark material. For Checkout Gym, Card Element migration and SaaS Starter, use the [November evidence](../../../../raw/github/stripe/ai/snapshots/2026-11-22-1bb4869/manifest.json) or the August baseline. This removal says nothing about support for the underlying payment APIs.

## November Baseline: `default-branch@1bb4869`

Exact `main` SHA `1bb486909cc36ce608181c2af62c4716ba9cd7c7`, collected 2026-11-22 and ingested 2026-11-23. This is a branch snapshot, not a package release. The August implementation evidence below remains valid for `1953b6c` and is not current installation guidance.

### Migration and provider configuration

- **Retired packages.** The [November README](../../../../raw/github/stripe/ai/snapshots/2026-11-22-1bb4869/files/README.md) says the deprecated packages “will receive no further updates, including security fixes”: `@stripe/agent-toolkit`, Python `stripe-agent-toolkit`, `@stripe/mcp`, `@stripe/ai-sdk`, and `@stripe/token-meter`. The old toolkit, local MCP bridge, and LLM package trees are absent from this baseline. Use the README's hosted MCP direction for agent tools and its Token Billing documentation reference for metering; neither implies a drop-in wrapper replacement. The linked historical branch was not collected.
- **Hosted MCP and separate plugin versions.** The [Agent Plugins configuration](../../../../raw/github/stripe/ai/snapshots/2026-11-22-1bb4869/files/providers/agent-plugins/plugin/mcp.json) declares `"type": "streamable-http"` and points to `https://mcp.stripe.com`; Antigravity also declares streamable HTTP. Claude, Cursor, Gemini and Grok use HTTP configurations for that endpoint; Gemini declares OAuth. Retained metadata versions: Agent Plugins and Antigravity `8.4.2`, Claude `0.15.2`, Cursor and Grok `0.13.2`, Gemini `0.1.0`. The README points Codex users to its curated install path; the formerly retained dedicated Codex provider tree is not the current distribution evidence. A manifest pointing to `main` is not a downstream version pin.
- **Claude hook side effects.** Startup can inspect local Stripe CLI version and authentication and, when the CLI is present, query the npm version; it does not install the CLI. Recognized skill use can trigger best-effort CLI analytics; `DISABLE_TELEMETRY` or `DO_NOT_TRACK` disables the skill reporting and feedback hooks, not startup checks. Sampled feedback can use tool payloads and recent local transcript context; the draft asks for user approval before sending. The failure hook's steering message is not a payment authorization control.

### Skills and checkout benchmarks

- **Integration planning.** The [best-practices skill](../../../../raw/github/stripe/ai/snapshots/2026-11-22-1bb4869/files/skills/stripe-best-practices/SKILL.md) lists `2026-11-18.endive` at this SHA, prefers Checkout Sessions for on-session payments, distinguishes off-session PaymentIntents and SetupIntents, and routes fulfillment through verified webhooks and payment status rather than the success page. The planner targets new integrations and material expansions, not general debugging or availability checks. Documentation lookup may require CLI authentication; the Projects workflow distinguishes CLI/MCP readiness from browser pairing.
- **Connect and Apps.** The [Connect recommendation skill](../../../../raw/github/stripe/ai/snapshots/2026-11-22-1bb4869/files/skills/connect-recommend/SKILL.md) maps seller-owned charges, single-recipient marketplace checkout, and delayed or multi-recipient distributions to direct charges, destination charges, and separate charges/transfers respectively. The adjacent verification lookup derives due buckets from documentation; it is not a live Accounts API response. The full Dashboard/non-direct charge guidance differs between matrices; treat it as outside the documented self-serve path, not a universal rejection or entitlement. The best-practices security reference still uses legacy Standard advice alongside Accounts v2 guidance. The Apps skill separates local UI preview, installed and activated script testing, and developer-hosted webhook processing. Its restricted-key and platform-key recommendations depend on context.
- **Directory, Pay, and billing.** Directory resolves counterparties and hands off; resolution is not authorization. The Pay skill requires confirmation before a business transfer, and a Payment Link fallback is not transfer success. The Metronome skill prefers Contracts to legacy Plans and distinguishes event acceptance from rating. The seasonal BFCM recipe is read-only at collection; its saved dashboard can display frozen data without a Stripe query on open, while refresh requires the relevant host/account access. This does not imply an offline-only artifact.
- **Benchmarks.** Retained examples cover [Card Element to Embedded Checkout](../../../../raw/github/stripe/ai/snapshots/2026-11-22-1bb4869/files/benchmarks/card-element-to-checkout/README.md), [Checkout Gym](../../../../raw/github/stripe/ai/snapshots/2026-11-22-1bb4869/files/benchmarks/checkout-gym/README.md) reconstruction of payment/setup/subscription Sessions, and [SaaS Starter](../../../../raw/github/stripe/ai/snapshots/2026-11-22-1bb4869/files/benchmarks/saas-starter-embedded-checkout/README.md) subscription migration with promotion handling. Reported methodology uses best-of-three scores, excludes infrastructure failures, and uses human review. These are benchmark documents, not API contracts or independently reproduced results.

The focused full ingest reads all 95 retained current files and relevant August source. The [comparison](../../../../tracking/github/repos/stripe/ai/comparisons/default-branch/1953b6c--1bb4869/comparison.json) is limited to retained-union paths. Skill guidance and plugin configuration do not establish live availability, eligibility, capabilities, or successful runtime behavior. No hooks, benchmark runs, or Stripe calls were executed.

## August baseline: `default-branch@1953b6c`

The sections from Evidence Boundary through Integration Benchmarks describe the August tree, not the January installation options.

## Evidence Boundary

- This page records behavior in the exact-SHA source capsule. It does not prove current upstream versions, private-preview access, merchant eligibility, or production enablement after the collection date.
- Package versions are independent and package-qualified. The repository itself has no single semantic version.
- The repository mixes product code, examples, skills, and benchmarks. Runtime source takes precedence when README or example claims conflict with implementation.
- The retained capsule excludes tests and lockfiles. It is sufficient for the public package surfaces and implementation paths summarized here, but a question requiring excluded internals may need a fresh clone and targeted source review.
- Benchmarks describe an evaluation method, not a product guarantee or a general comparison of payment providers.

## Grounding Excerpts

> "This repo is the one-stop shop for building AI-powered products and businesses on top of Stripe."
>
> `raw/github/stripe/ai/snapshots/2026-08-13-1953b6c/files/README.md:5`

> "Stripe Billing for LLM Tokens is currently only available to organizations participating in the Billing for LLM Tokens Private Preview."
>
> `raw/github/stripe/ai/snapshots/2026-08-13-1953b6c/files/llm/README.md:7`

> "**Tool Calling**: Function calling and tool use aren't currently supported by the llm.stripe.com API"
>
> `raw/github/stripe/ai/snapshots/2026-08-13-1953b6c/files/llm/ai-sdk/provider/README.md:227`

> "Tools are fetched from `mcp.stripe.com`. If the server is unreachable, initialization fails with no fallback."
>
> `raw/github/stripe/ai/snapshots/2026-08-13-1953b6c/files/tools/typescript/MIGRATION.md:26`

> "The score on an individual task is the best score of 3 runs. Failing runs due to observed infrastructure failures were discarded, and the best scoring run transcript was human reviewed by a Stripe engineer for run integrity."
>
> `raw/github/stripe/ai/snapshots/2026-08-13-1953b6c/files/benchmarks/README.md:28`

## Package Baseline

| Package | Version at SHA | Role | Important boundary |
| --- | --- | --- | --- |
| `@stripe/ai-sdk` | `0.1.3` | Vercel AI SDK provider and meter | Private preview; provider proxies through `llm.stripe.com` |
| `@stripe/token-meter` | `0.1.0` | Meter native OpenAI, Anthropic, and Gemini usage | Fire-and-forget reporting can undercount when event delivery fails |
| `@stripe/mcp` | `0.3.3` | Local stdio bridge to Stripe's remote MCP | Tool availability follows API-key or RAK permissions |
| `@stripe/agent-toolkit` | `0.9.1` | TypeScript framework adapters | MCP-only architecture from `0.9.0`; async initialization required |
| `stripe-agent-toolkit` | `0.7.0` | Python framework adapters | Fetches remote MCP tools; lifecycle and network availability matter |

This table reports the ingested snapshot, not the latest packages currently published upstream.

## LLM Token Billing

### Stripe AI SDK provider

The provider routes Vercel AI SDK requests for OpenAI, Anthropic, and Google models through `https://llm.stripe.com`. A Stripe customer can be attributed at provider, model, or individual-request level, with the narrower request scope taking precedence.

Tool calling is rejected by both the v2 and v3 provider implementations. The provider README agrees, but its examples README lists tool calling as a feature and includes a tool-calling section. For this SHA, the implementation and provider README are authoritative: applications needing tools should use a native model SDK or another AI SDK provider and meter the resulting usage separately.

### Native and AI SDK meters

`@stripe/token-meter` extracts usage from OpenAI Chat, Responses, and Embeddings; Anthropic Messages; and Gemini GenerateContent responses, including streaming paths. The AI SDK meter provides equivalent wrappers for AI SDK v2 and v3. Native SDK ownership means model features such as tool/function calling can still be used independently of the Stripe proxy provider limitation.

Both meters send Stripe Billing v2 meter events. The default event is `token-billing-tokens`; the payload contains the Stripe customer, token count, normalized provider/model, and `input` or `output` token type.

The reporting path is intentionally fire-and-forget. It catches and logs Stripe failures without interrupting model generation. That protects request latency, but creates a billing-reliability boundary: production integrations need independent error monitoring, reconciliation, and a recovery strategy or failed event delivery can silently undercount usage.

## MCP and Agent Toolkits

The remote MCP endpoint is `https://mcp.stripe.com` and supports OAuth clients. The local `@stripe/mcp` package exposes a stdio bridge authenticated with a secret or restricted API key and can pass a connected account through `Stripe-Account`. A restricted key's permissions determine the exposed tools; integrations should use least privilege and should not assume a fixed tool catalog.

The TypeScript `@stripe/agent-toolkit` supports AI SDK, LangChain, OpenAI, and MCP adapters. Version `0.9.0+` replaced the older direct-API architecture with remote MCP tool discovery and execution, changed tool names to `snake_case`, removed action-list configuration, and removed metered-billing middleware. Initialization is asynchronous, remote MCP availability is mandatory, and clients must close the connection.

The Python `stripe-agent-toolkit` adapts remote Stripe MCP tools for OpenAI Agents, LangChain, CrewAI, and Strands. It has the same network and lifecycle boundary and supports Stripe account/customer context. Neither toolkit has a direct Stripe SDK fallback when the remote MCP service is unavailable.

The TypeScript README still demonstrates a synchronous constructor/get-tools pattern that conflicts with the migration guide and implementation. For `0.9.1`, use the awaited factory or explicitly await initialization, and close the toolkit when finished.

## Skills and Plugins

The repository carries Stripe-authored skills for best practices, Connect recommendations, Stripe Apps, documentation search, projects, directory navigation, and SDK/API upgrades. Provider manifests distribute these instructions to Claude, Codex, Cursor, Grok, Gemini, and Kiro environments. The skills are synchronized from Stripe documentation's `.well-known/skills` surface, so they are operational guidance rather than a separately versioned SDK.

The Connect guidance emphasizes Accounts v2 and explicit merchant decisions for Dashboard access, fee responsibility, and loss responsibility. A security reference elsewhere in the same snapshot still uses legacy Standard/Express/Custom terminology. Version-specific Connect advice should therefore follow the focused Accounts v2 skill and canonical Stripe documentation, while treating the legacy reference as an internal inconsistency.

Several skill references embed volatile current-version statements. Those values are evidence for this SHA only and must not be presented as the latest Stripe API or SDK versions without recollection.

## Integration Benchmarks

The benchmark corpus covers Checkout migration, embedded Checkout, partial payments, subscription flows, and SDK upgrades. Runs use a containerized agent harness with shell, editing, and computer-use tools; `search_stripe_documentation` is the only added Stripe documentation resource. Each task reports the best of three runs, discards observed infrastructure failures, and subjects the selected transcript to human integrity review.

These choices make the corpus useful for evaluating Stripe integration agents under its stated setup, but best-of-three selection and discarded failures must remain visible when interpreting scores. The benchmark solutions are implementation examples, not canonical product documentation.

## Related

- Company: [[stripe]]
- January guidance: [[stripe-agent-skills]], [[stripe-accounts-v2]], [[stripe-agentic-commerce]], [[stripe-projects]], [[stripe-apps]]
- Concepts: [[ai-developer-tools]], [[stripe-usage-based-billing]]
- Documentation overview: [[source-stripe-building-with-ai]]
- History: [[changelog-github-ai]]

## Raw Sources

- [January snapshot manifest](../../../../raw/github/stripe/ai/snapshots/2027-01-01-335fe82/manifest.json) and [ingest packet](../../../../tracking/github/repos/stripe/ai/ingest-packets/github-f44a78d3364af443296e/packet.md)
- November to January: [comparison manifest](../../../../tracking/github/repos/stripe/ai/comparisons/default-branch/1bb4869--335fe82/comparison.json), [change summary](../../../../tracking/github/repos/stripe/ai/comparisons/default-branch/1bb4869--335fe82/comparison.md), [retained diff](../../../../tracking/github/repos/stripe/ai/comparisons/default-branch/1bb4869--335fe82/diff.patch)
- [November snapshot manifest](../../../../raw/github/stripe/ai/snapshots/2026-11-22-1bb4869/manifest.json)
- [August-to-November comparison manifest](../../../../tracking/github/repos/stripe/ai/comparisons/default-branch/1953b6c--1bb4869/comparison.json)
- [Snapshot manifest](../../../../raw/github/stripe/ai/snapshots/2026-08-13-1953b6c/manifest.json) — exact-SHA capsule, selected/excluded inventory, and hashes
- [Repository README](../../../../raw/github/stripe/ai/snapshots/2026-08-13-1953b6c/files/README.md) — repository purpose and directory map
- [LLM overview](../../../../raw/github/stripe/ai/snapshots/2026-08-13-1953b6c/files/llm/README.md) — preview status and provider-versus-meter selection
- [AI SDK provider README](../../../../raw/github/stripe/ai/snapshots/2026-08-13-1953b6c/files/llm/ai-sdk/provider/README.md) — provider setup, attribution, and unsupported features
- [Provider v3 implementation](../../../../raw/github/stripe/ai/snapshots/2026-08-13-1953b6c/files/llm/ai-sdk/provider/stripe-language-model-v3.ts) — request conversion and tool rejection
- [Token meter README](../../../../raw/github/stripe/ai/snapshots/2026-08-13-1953b6c/files/llm/token-meter/README.md) — supported model SDKs and event shape
- [Meter event logging](../../../../raw/github/stripe/ai/snapshots/2026-08-13-1953b6c/files/llm/token-meter/meter-event-logging.ts) — v2 event calls and failure handling
- [MCP README](../../../../raw/github/stripe/ai/snapshots/2026-08-13-1953b6c/files/tools/modelcontextprotocol/README.md) — local/remote configuration and permission boundary
- [TypeScript migration guide](../../../../raw/github/stripe/ai/snapshots/2026-08-13-1953b6c/files/tools/typescript/MIGRATION.md) — direct API to MCP transition
- [Python toolkit README](../../../../raw/github/stripe/ai/snapshots/2026-08-13-1953b6c/files/tools/python/README.md) — Python adapters and setup
- [Skills index](../../../../raw/github/stripe/ai/snapshots/2026-08-13-1953b6c/files/skills/README.md) — skill catalog and synchronization source
- [Benchmark methodology](../../../../raw/github/stripe/ai/snapshots/2026-08-13-1953b6c/files/benchmarks/README.md) — evaluation setup and scoring method
