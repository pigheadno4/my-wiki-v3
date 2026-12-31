---
title: "GitHub: PayPal AI Toolkit"
type: source
date_ingested: 2026-12-31
original_format: github-repo
raw_files:
  - "github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/manifest.json"
tags: [paypal, github, ai-toolkit, developer-tools, agent-skills, mcp, checkout, sandbox]
---

## Overview

[paypal/AI-Toolkit](https://github.com/paypal/AI-Toolkit/tree/89ac03f4f7fe27a45163ebeae44a61899735cdd4) supplies a coding-agent plugin named `paypal`. It helps developers select an integration, diagnose code and use PayPal's sandbox. It is distinct from the [[source-paypal-agent-toolkit|Agent Toolkit libraries]] for building an application's own agent and from [[agentic-commerce|shopping on a buyer's behalf]].

## Key takeaways

- Identify the SDK and gateway before following a suggestion. The [best-practices skill](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/SKILL.md#L54) defaults new web projects to v6, keeps v5 references for existing integrations and excludes native iOS and Android SDKs.
- The [Codex manifest](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/.codex-plugin/plugin.json) exposes skills and a sandbox MCP connection. Do not assume the Claude and Cursor slash commands or a production connection.
- Treat the doctor report as guidance. Its React check misses the v6 provider, and its optional sandbox order probe does not test the merchant's own checkout or capture handling.

## Details

### Baseline: `default-branch@89ac03f`

Collected and ingested 2026-12-31 at `main` commit `89ac03f4f7fe27a45163ebeae44a61899735cdd4`. The [private package manifest](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/package.json) and plugin descriptors say `1.2.0`. The newest stable Git tag observed during discovery was [v1.1.0](https://github.com/paypal/AI-Toolkit/tree/v1.1.0), five commits earlier. This is an **unreleased branch snapshot**, not a release record, npm publication or proof of a marketplace rollout. For future comparisons see [[changelog-github-ai-toolkit]].

### What each agent loads

| Host | Plugin interface at this commit | Sandbox connection |
| --- | --- | --- |
| [Claude Code](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/.claude-plugin/marketplace.json) | Two skills, five commands and a pre-edit reminder | Shared SSE configuration |
| [Codex](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/.agents/plugins/marketplace.json) | Local marketplace entry; natural language invokes skills and MCP tools | Shared SSE configuration |
| [Cursor](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/.cursor-plugin/plugin.json) | Skills and commands; the plugin declares a required sandbox token variable | Shared SSE configuration |
| [IBM Bob](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/.bob/mcp.json) | README describes automatic skill discovery and browser authentication | Streamable HTTP at `https://mcp.sandbox.paypal.com/mcp`; no token embedded in this file |

The [shared configuration](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/.mcp.json) uses `https://mcp.sandbox.paypal.com/sse` and a bearer header populated from `PAYPAL_SANDBOX_ACCESS_TOKEN`. The [setup guide](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/commands/setup.md) checks this connection separately from the merchant app's server credentials. Neither is the browser SDK initialization token. The [MCP reference](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/mcp-tools.md) lists orders, invoices, subscriptions, disputes, catalog, shipment and reporting. Its remote shopping tools require a commerce feature header absent from the supplied configuration. The illustrated inventory is not a live tool count.

The [routing skill](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-routing/SKILL.md#L25) selects a local guide or command by intent. For some checkout and migration questions it also points to language-specific snippets in the separate `paypal/ruleshub` repository. The snapshot preserves those references, not the external rules or the MCP service implementation.

| Command in the [README](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/README.md#L150) | What the retained instructions cover |
| --- | --- |
| [setup](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/commands/setup.md) | Connection, token status and refresh. Distinguish missing tools, expired credentials, invalid headers and rate limits. |
| [sandbox](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/commands/sandbox.md) / [test-accounts](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/commands/test-accounts.md) | Separate test credentials, buyer and seller roles, declined payments, Venmo, Pay Later, Fastlane, disputes and webhook scenarios. |
| [doctor](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/commands/doctor.md) | Symptom and pre-launch checklists; may use connected sandbox tools to list products and create a test order. It is not necessarily read-only. |
| [explain-error](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/commands/explain-error.md) | Distinguishes API errors, payer action, permission problems and duplicate requests; covers Orders, Vault, stored credentials, Payouts, webhooks and subscriptions. |

> [!warning] Contradiction - review is not enforcement
> The [README](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/README.md#L202) describes a required pre-write check. The actual [Claude hook](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/hooks/hooks.json#L2) says “Informational only — never blocks an edit.” It can remind on `Write|Edit`; it does not enforce payment correctness.

> [!warning] Contradiction - external RulesHub instructions versus toolkit examples
> The router points Venmo questions to Expanded, but [[source-github-ruleshub|RulesHub at f46b10a]] puts its dedicated Venmo walkthrough in Standard. Its upgrade packs defer React despite the toolkit's v6 reference. They also show a function in argument two of `start()` and a mixed-case Fastlane REST payload, both contrary to that reference. Check the selected file against the package and sample before implementing it. The independent [[changelog-github-ruleshub|RulesHub baseline]] does not change what the toolkit contained at `89ac03f`.

### Checkout, Venmo and saved methods

- **v5:** the [checkout reference](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/checkout.md) shows Buttons, server-created Orders v2 orders and server-side capture or authorization after approval. For Venmo the [standalone button example](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/venmo.md#L14) tests the instance's `isEligible()` before rendering and keeps PayPal as fallback.
- **v6:** initialize the SDK, check `findEligibleMethods()`, then create a payment session. The [one-time example](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/js-sdk-v6.md#L143) passes `createOrder()` as the second argument to `start`, a Promise resolving to `{ orderId }`. Its warning concerns a function **in that argument position**. The [[source-github-v6-web-sdk-sample-integration|later direct sample at 54e132e]] instead puts `createOrder` in session options and calls `start()` on click. Use one provisioning path. Neither approval nor an HTTP success alone proves the capture completed.
- **Saving:** the [session table](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/js-sdk-v6.md#L169) lists PayPal, Credit and card save sessions. Its Venmo example uses `venmo-payments`, `methods.isEligible("venmo")` and `createVenmoOneTimePaymentSession` for US/USD web checkout. This omission of a Venmo save example does not negate [[source-github-paypal-js|React's VenmoSavePaymentButton]] or establish native vault support. A `VENMO_HANDLE` in [Payouts](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/payouts.md) is a recipient, not a checkout token.
- **Token errors:** the [Vault error guide](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/commands/explain-error.md#L48) distinguishes missing enablement, a setup token still requiring payer approval, a setup token already exchanged, and a vault ID for the wrong payment source. A setup token is not the reusable payment token. See [[paypal-vault]] for the separate provider, channel and merchant conditions.
- **Subscriptions:** the [v5 guide](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/subscriptions.md) uses an active plan and verifies subscription status server-side. The [v6 example](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/js-sdk-v6.md#L348) uses recurring eligibility and a subscription ID rather than a one-time order ID.

> [!warning] Contradiction - React provider and v5 Venmo eligibility
> [Doctor](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/commands/doctor.md#L154) expects `PayPalScriptProvider` for both versions. [[source-github-paypal-js|React 11.0.0]] exports v6 `PayPalProvider` at the root and the v5 provider under `/sdk-v5`. Separately, the [Venmo reference](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/venmo.md#L25) denies a standalone `paypal.isFundingEligible` helper. The [[source-paypal-javascript-sdk-reference|v5 funding-eligibility reference]] documents it and the package declares it optional. The instance guard remains useful without assuming that every script includes the helper.

### Fastlane and webhook diagnostics

The [direct v5](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/fastlane.md#L44) and [direct v6](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/js-sdk-v6.md#L492) paths differ in initialization but send the resulting single-use token to Orders v2 under `payment_source.card.single_use_token`. The [Braintree variant](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/fastlane-braintree.md#L53) uses a gateway client token and sends the payment token ID as a Braintree nonce. [[paypal-fastlane]] maps the handoff. The routing table's component-name shortcut disagrees with the detailed examples: both use `FastlanePaymentComponent` for Quick Start.

The [webhook walkthrough](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/webhook-sandbox.md#L141) uses REST for subscription management, history and resend. A simulation tests the listener and payload shape, not the standard verification endpoint against a real subscription. For that test use a real sandbox transaction or resend, pairing one delivery's headers and original body with its webhook ID. Check the verification result, not HTTP 200 alone. The history watcher observes app-wide events and deduplicates event IDs; it is neither a per-subscription filter nor a signature check.

> [!warning] Contradiction - webhook and token diagnostics
> [Doctor](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/commands/doctor.md#L219) suggests HTTP 200 on a failed signature, while the [webhook reference](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/webhooks.md#L25) says 4xx. Neither makes an unverified notification trustworthy. The [sandbox walkthrough](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/webhook-sandbox.md#L43) assumes nine hours for token life; [authentication](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/authentication.md) says up to eight depending on scope. Use the returned `expires_in`, not a fixed lifetime.

> [!warning] Contradiction - local verification in the Developer CLI
> [Doctor's webhook checks](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/commands/doctor.md#L218) flag the absence of a verification API call. The [[source-github-developer-cli|Developer CLI listener at 2124108]] instead checks the signature locally using the original request body and a PayPal certificate. It returns 401 for verification failure and 200 for valid events, including redeliveries. A missing postback alone is not evidence that this listener skips verification.

## Related

- Company: [[paypal]]
- Concepts: [[paypal-ai-toolkit]], [[ai-developer-tools]], [[paypal-checkout]], [[paypal-vault]], [[paypal-fastlane]]
- Evidence boundaries: [[source-github-paypal-sdk-client]] describes namespace handling, not a recommendation to mix SDK versions. [[source-github-v6-web-sdk-sample-integration]] owns the executable direct examples.

## Raw Sources

- [Immutable snapshot manifest](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/manifest.json) and [review packet](../../../../tracking/github/repos/paypal/ai-toolkit/ingest-packets/github-14aa5db61af2c1acbcf5/packet.md). All 38 retained files were read. This is not a full repository mirror. No plugin installation, MCP session or payment execution was performed.
- [README](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/README.md), [best practices](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/SKILL.md), [routing](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-routing/SKILL.md), [plugin configuration](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/.claude-plugin/plugin.json) and [Cursor catalog](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/.cursor-plugin/marketplace.json). The other configuration and command files are linked above.
- Additional references: [expanded checkout and wallets](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/expanded-checkout.md), [3D Secure](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/3d-secure.md), [Pay Later](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/bnpl.md), [invoicing](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/invoicing.md), [disputes/refunds](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/disputes-refunds.md) and [agentic commerce](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/agentic-commerce.md).
- Repository context: [contribution guide](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/CONTRIBUTING.md), [security policy](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/SECURITY.md) and [license](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/LICENSE).
