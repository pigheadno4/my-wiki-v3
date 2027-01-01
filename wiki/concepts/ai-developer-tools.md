---
title: "AI Developer Tools for Payments"
type: concept
category: trend
tags: [ai, mcp, llm, agent-skills, developer-tools, stripe, paypal, agentic-commerce]
---

## Definition

AI developer tools for payments are platforms, SDKs, protocols, and integrations that help developers build payment integrations using AI assistance — LLMs, code agents, and AI-powered coding environments. Distinct from [[agentic-commerce]] (AI agents acting as buyers); this concept covers AI as the *developer's assistant*.

## Tool Categories

| Category | Description | Examples |
| --- | --- | --- |
| MCP servers | Expose payment API as tools callable by AI agents | Stripe MCP, PayPal MCP |
| Agent skills | Curated instructions for LLMs on best integration practices | Stripe agent skills, [[paypal-ai-toolkit]] |
| LLM SDK integrations | Libraries connecting payment actions to LLM frameworks | PayPal agent toolkit (LangChain, CrewAI, etc.) |
| AI coding platform integrations | Pre-built payment support in vibe-coding platforms | Stripe on Base44/Replit/v0/Manus |
| IDE AI assistants | Payment-aware AI embedded in developer IDEs | Stripe VS Code AI Assistant |
| Plain text / llms.txt | Docs served as LLM-friendly markdown | Stripe `.md` URL suffix, `/llms.txt` |

## Platform Implementations

### Stripe

At `335fe82` (collected 2027-01-01), [[stripe-agent-skills]] covers hosted MCP, independently versioned provider plugins and a repository install option that follows `main`. The five earlier package deprecations still apply.

> [!warning] Contradiction
> The [Stripe AI repository](../sources/stripe/github/source-github-ai.md) README still mentions benchmarks, but the tree at this SHA no longer includes them. The November and August examples below are historical.

At `stripe/ai` commit `1bb4869` (2026-11-22 collection), the repository recommends the hosted Stripe MCP endpoint directly, with OAuth supported, and focuses on skills, provider plugins, and benchmarks. Its README marks the local MCP bridge, both agent toolkits, and both token-billing packages below as deprecated without further updates, including security fixes. For token billing, it points to Stripe's Token Billing documentation rather than to those packages. This is repository guidance, not verification of a live endpoint or feature entitlement.

**August baseline (`1953b6c`), retained for historical queries:**

- **MCP server**: Remote endpoint at `mcp.stripe.com`; OAuth clients are supported, while the local `@stripe/mcp` stdio bridge uses an API key or restricted key. Restricted-key permissions control available tools.
- **Agent toolkits**: TypeScript `@stripe/agent-toolkit@0.9.1` and Python `stripe-agent-toolkit@0.7.0` adapt remote MCP tools to AI frameworks. They require asynchronous remote initialization and have no direct Stripe SDK fallback.
- **LLM token billing**: `@stripe/ai-sdk@0.1.3` proxies model calls through `llm.stripe.com`; `@stripe/token-meter@0.1.0` meters native model SDK responses. Both are private-preview evidence at the retained SHA, and proxy tool calling is unsupported.
- **Agent skills**: Repository-backed skills cover integration best practices and additional Connect, Stripe Apps, documentation, project, directory, and upgrade workflows. Install via npx / Claude Code / Cursor:
  - `stripe-best-practices` — API selection, Connect (Accounts v2), billing, Treasury, security (keys/webhooks/OAuth), deprecated API migration
  - `stripe-projects` — new app/repo setup, Stripe Projects CLI bootstrapping
  - `upgrade-stripe` — API version + SDK upgrades

**Other documentation references:**

- **AI coding platforms**: Base44, Manus, Replit, v0 — pre-built Stripe integrations, no account needed; claimable sandboxes for platform builders
- **VS Code AI Assistant**: via Stripe VS Code extension; Copilot (`@stripe`) or standalone chat
- **Plain text docs**: add `.md` to any Stripe docs URL; `/llms.txt` follows emerging standard

See [[source-stripe-building-with-ai]] for the documentation overview and [Stripe AI repository evidence](../sources/stripe/github/source-github-ai.md) for all three exact-SHA snapshots.

See [[source-stripe-agents-plugin]] for the November 7, 2026 Stripe documentation on automatic and provider-specific agent plugin installation.

### PayPal

- **Terminal tooling:** [[paypal-developer-cli]] documents project and global skill installation and updates. The [[source-github-developer-cli|public assets repository]] does not identify the installed skill revision or establish CLI availability.
- **Rule packs:** [[paypal-ruleshub]] supplies migration mappings and snippets referenced by the coding-agent plugin. Track their commit separately: a link to a branch does not pin its contents.
- **Coding-agent plugin:** [[paypal-ai-toolkit]] at `89ac03f` pairs integration and routing skills with sandbox MCP. Claude Code and Cursor expose commands, Codex uses natural language, and IBM Bob uses a separate Streamable HTTP configuration. This is distinct from embedding the Agent Toolkit in a merchant app. See [[source-github-ai-toolkit]].
- **MCP server**: Remote MCP hosted by PayPal; also supports local MCP setup. Integrates with Claude Desktop, Cursor, etc.
- **Agent toolkit**: 6 framework integrations (LangChain, CrewAI, OpenAI Agents SDK, Agno, Vercel AI, Google ADK); 30 tools across 7 categories (orders, products, subscriptions, invoicing, shipment, disputes, payouts)
- **LLM integration**: Anthropic + OpenAI SDKs; system prompt + tool schema injection pattern
- **Prompt best practices**: 5 principles — specify payment intent, include context, use structured responses, handle errors gracefully, scope permissions

See [[source-paypal-ai-developer-tools]], [[source-paypal-agent-toolkit]].

## Key Patterns

- **MCP (Model Context Protocol)**: Emerging standard for exposing APIs as callable tools for AI agents. Both PayPal and Stripe now have MCP servers
- **Agent skills / instructions**: Pre-written LLM instructions encoding integration best practices — reduces hallucination and improves code quality
- **llms.txt standard**: Emerging convention for making web content LLM-accessible (plain markdown, structured navigation)
- **Claimable sandboxes**: Test environments that AI platforms can provision for users without account creation (Stripe-specific)
- **Remote-tool dependency**: Agent toolkits can be framework adapters rather than local payment SDKs; network availability, least-privilege MCP credentials, initialization, and cleanup become integration requirements
- **Repository evidence quality**: Runtime code can contradict examples or general guidance. Version-aware answers should prioritize exact-SHA implementation and identify private-preview or volatile claims

## Open Questions

- How do PayPal and Stripe MCP server tool sets compare in breadth and quality?
- Which AI coding platforms support PayPal natively vs Stripe?
- How do agent skills from different providers differ in accuracy and coverage?

## Key Players

- [[stripe]] — MCP server, agent skills (Claude Code / Cursor / npx), VS Code AI assistant, claimable sandboxes
- [[paypal]] — MCP server (remote + local), agent toolkit (6 frameworks, 30 tools), LLM SDK integration, prompt best practices
