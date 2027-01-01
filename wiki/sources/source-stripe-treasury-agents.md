---
title: "Stripe — Treasury for agents"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/agents"
raw_files:
  - "stripe-treasury-agents-2026-12-29.md"
  - "stripe-treasury-agents-2026-11-07.md"
tags: [stripe, treasury]
---

## December 29, 2026 · Treasury for agents

Stripe’s December 29, 2026 guide describes five public preview Treasury tools for AI agents using Stripe’s MCP server. Users choose permissions for each capability and by default must review and approve agent actions that result in live money movement.

- Use OAuth for access on behalf of a Stripe user or an agent API key for independent, persistent application access. OAuth refresh tokens expire after 14 days. Refreshing cannot extend the session beyond 14 days from initial authorization. Reconnect and authorize again after expiry (L149–L158).
- OAuth users can grant different permissions across live mode accounts and sandboxes. Administrators configure team access separately by environment. Managing another user’s sessions requires team management permissions. Revocation affects only the account or organization and environment being viewed (L154, L162–L185).
- `get_balance_summary` requires both balance and financial account read permissions. `transfer_money` between supported Stripe balances requires both outbound transfer and payout write permissions. Currency conversion, recipient setup and sending money each require their own write permission (L193–L197).

November 7, 2026 described Codex setup and the agent key environment variable, then covered OAuth consent without specifying session expiry (L69–L87, L133–L140). December 29, 2026 adds the Codex OAuth login command, clarifies key configuration, adds Muse setup and documents the 14-day OAuth session limit and reauthorization step (L69–L93, L120–L128, L149–L158). The five public preview tools, required permissions and default live money movement approval rule stayed the same (November 7 L167–L181, December 29 L187–L199).

Evidence — [[raw/stripe-treasury-agents-2026-12-29|Treasury for agents, December 29]] · Codex L69–L93, Muse L120–L128, OAuth session expiration L156–L158, session management L162–L185 and Supported tools L187–L199.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-treasury-agents-2026-12-29|December 29, 2026 · Treasury for agents]]

- [[raw/stripe-treasury-agents-2026-11-07|treasury/agents · 2026-11-07]]
