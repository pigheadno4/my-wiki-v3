---
title: "Stripe — Treasury for agents"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/agents"
raw_files:
  - "stripe-treasury-agents-2026-11-07.md"
tags: [stripe, treasury]
---

## Overview

The November 7, 2026 guide described five public preview Treasury tools for AI agents using Stripe’s Model Context Protocol (MCP) server. It covered authentication, permissions, session revocation and the default requirement for user review and approval of actions that result in live money movement (L131–L181).

## Key takeaways and detail locators

- OAuth let a client act on behalf of a Stripe user. Users could authorize one or more live mode accounts or sandboxes and grant different permissions in each environment. Agent API keys supported independent, persistent access for AI applications (L133–L138).
- The guide covered setup for Cursor, Claude Code, Claude Desktop, Codex, ChatGPT, VS Code and other MCP clients. It directed Claude Code users to reference an agent API key through an environment variable instead of passing the key on the command line. Codex configuration used the environment variable’s name (L11–L129, L41–L55, L81–L87).
- Administrators could enable or disable team-wide MCP access separately for live mode and sandboxes. Users could revoke their own OAuth sessions. Viewing or revoking another user’s sessions required permission to manage team members, which the Administrator role included (L142–L161).
- Revoking one or all listed sessions affected only the account or organization and the live mode or sandbox environment being viewed. Sessions remained active for accounts outside that scope (L161–L165).
- `get_balance_summary` displayed an interactive summary across the Stripe balance and Treasury accounts. It required both `Balance: Read` and `Money Management Financial Accounts: Read` (L173–L174).
- `convert_currency` converted funds within a Treasury account and required `Currency Conversions: Write` (L175).
- `send_money` sent funds from a Treasury account to a recipient and required `Money Management Outbound Payments: Write`. `setup_recipient` configured a recipient account for those payments and required `Recipient Configuration: Write` (L176–L177).
- `transfer_money` moved funds between supported Stripe balances and required both `Money Management Outbound Transfers: Write` and `Payouts: Write` (L178–L179).
- Users could choose permissions for each capability during setup. By default, they had to review and approve any agent action resulting in live money movement (L181).
- The guide linked to [Treasury availability](https://stripe.com/money-management/availability#explore) without specifying eligible regions (L9).

## Related

- [[stripe]]
- [[stripe-treasury]]

## Raw Sources

- [[raw/stripe-treasury-agents-2026-11-07|treasury/agents · 2026-11-07]]
