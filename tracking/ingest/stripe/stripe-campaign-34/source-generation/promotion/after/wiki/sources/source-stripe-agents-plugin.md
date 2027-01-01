---
title: "Stripe — Agent plugins for Stripe"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/agents/plugin"
raw_files:
  - "stripe-agents-plugin-2026-11-07.md"
tags: [stripe, developer-tools, ai-agents, plugins, stripe-cli, mcp]
---

## Summary

Stripe's November 7, 2026 guide describes agent plugins that provide Stripe skills, developer guidance and access to live Stripe account data. The guide lists automatic setup for Claude Code, Codex, Cursor, Grok, Kiro and OpenClaw (raw lines 7–11).

## Automatic setup with the Stripe CLI

The guide gives `npm install -g @stripe/cli@latest` followed by `stripe agent setup`. It says setup detects the developer's agents and runs the applicable commands. See the [CLI agent setup reference](https://docs.stripe.com/cli/agent/setup) for the command's own documentation (raw lines 13–22).

- [[raw/stripe-cli-agent-setup-2026-11-07]] — Exact website agent setup and plan-only inspection reference.

## Manual setup by agent

| Agent | Command or action shown in the capture |
| --- | --- |
| Claude Code | Run `claude plugin install stripe@anthropic-plugin-directory` in the project directory. |
| Codex | Run `codex plugin add stripe@openai-curated` in the project directory. |
| Cursor | Run `/add-plugin stripe` in Cursor chat. |
| Grok | Run `grok plugin install stripe --trust` in the project directory. |
| Kiro | Run `/powers install stripe` in Kiro chat or follow the guide's installation link. |
| OpenClaw | The example clones the `plugins/agent-plugin` branch of `stripe/ai` into a temporary directory, then runs `openclaw plugins install --force /tmp/stripe`. |

These are the commands and contexts from raw lines 24–77. For other agents, Stripe documents `stripe agent setup` as a way to install agent skills. It separately links manual Stripe MCP server setup for live account data and supported actions (raw lines 79–86). The [Stripe MCP server](https://docs.stripe.com/mcp.md) and [agent skills](https://docs.stripe.com/skills.md) guides cover those topics.

## Related Pages

- [[stripe]]
- [[ai-developer-tools]]
- [[stripe-cli]]
- [[source-stripe-building-with-ai]]

- [[source-stripe-atlas-agents]] — Separate Atlas application preparation flow using the agent tooling.

- [[source-stripe-dashboard-console#November 2026 Stripe Dashboard Console]] — Dashboard Console for the separately scoped Stripe CLI interface.

- [[source-stripe-data-analyze-with-ai#November 2026 analyzing Stripe data with AI]] — Dated AI analysis integration options, permissions and source routes.

- [[source-stripe-directory#November 2026 Stripe service directory]] — Stripe service directory discovery and related onboarding routes.

## Raw Sources

- [[raw/stripe-agents-plugin-2026-11-07|Stripe agent plugins setup guide, captured 2026-11-07]]
