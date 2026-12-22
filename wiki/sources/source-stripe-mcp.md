---
title: "Stripe — Model Context Protocol (MCP) Server for AI Agents"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/mcp"
raw_files:
  - "stripe-mcp-2026-11-07.md"
tags: [stripe, agentic-commerce]
---

## Overview

The November 7, 2026 guide describes how AI agents use Stripe’s MCP server to interact with the Stripe API and search documentation and support articles. It covers client setup, OAuth and agent API keys, environment-specific access controls, Dashboard confirmation and retries, and the separate authentication requirements for Connect platforms acting on behalf of connected accounts.

## Key takeaways and detail locators

- **Recommended setup** — `## Set up Stripe MCP with a plugin  (Recommended)` recommends installing the latest Stripe CLI with `npm install -g @stripe/cli@latest` and running `stripe agent setup`. The command detects agents and runs the applicable setup commands. Stripe plugins configure the MCP server and install and maintain Stripe skills.
- **Manual setup** — `## Manually set up Stripe MCP` gives client-specific instructions for Cursor, Claude Code, Claude Desktop, Codex, ChatGPT, VS Code and other clients using `https://mcp.stripe.com`. Claude Code and Codex have separate environment-variable configurations for agent API keys. For Claude Team and Enterprise workspaces, an owner must add the connector before members can connect their Stripe accounts.
- **Authentication** — `## Manage MCP access and sessions` and `## Authenticate Stripe MCP` recommend OAuth for interactive clients acting on behalf of a Stripe user. The user can authorize one or more live accounts or sandboxes and assign different permissions to each environment. Agent API keys provide independent, persistent access. Autonomous clients unable to use OAuth should send an agent API key with only the necessary permissions as a bearer token in the `Authorization` header.
- **Key migration** — `Update API key authentication by November 30, 2026` instructed users to migrate by November 30, 2026. Stripe announced that starting in December it would reject full-access secret keys and restricted API keys without the Agent tag with a `401` response and an OAuth discovery challenge. The guide directs users to reconnect with OAuth or create new agent API keys. When replacing a key, test the new configuration in a sandbox before expiring the old key.
- **Team access and revocation** — `### Manage MCP access for all team members`, `### Manage your sessions` and `### Manage sessions as an administrator` describe separate Dashboard controls for live mode and sandboxes. Administrators can enable or disable team access. Users can revoke their own OAuth sessions in user settings. Viewing or revoking another user’s sessions requires team-member-management permissions. Revocation applies only to the current account or organization and environment. Sessions remain active for accounts outside that scope.
- **Tools and precautions** — `## Tools` and `### Supported API methods` list API search and parameter lookup, `stripe_api_read` for `GET`, `stripe_api_write` for `POST`, `PATCH`, `PUT` and `DELETE`, and specialized tools. Stripe recommends enabling client tool approval to review calls before execution and taking precautions against prompt injection when combining MCP servers. The guide labels Analytics capabilities as preview and Treasury as public preview. Creating a Metric Query Result is private preview and creating a Query Run is public preview.
- **Dashboard confirmation** — `## Confirm actions by agents acting on your behalf` explains that Stripe can require Dashboard approval for particular actions by agents using the user’s credentials. The **Human confirmation** label identifies actions such as creating a refund. Other actions using the same `stripe_api_write` tool can follow a different approval flow. Stripe’s confirmation is separate from client tool approval, and account-specific rules can require additional reviews.
- **Approval and retry** — Under `## Confirm actions by agents acting on your behalf`, the user follows the agent-provided URL, reviews the request in the Dashboard and clicks **Approve**. Stripe gives the agent an approval token. The user must then tell the agent to retry the operation, which requires no further human confirmation. An action expires if the user does not approve it within 24 hours.
- **Connect platforms** — `## Use MCP with connected accounts` says tools default to the account associated with the OAuth session or API key. To retrieve or update resources on behalf of a connected account, a platform must authenticate with its own agent API key, grant only the necessary connected-account permissions and pass the connected account’s ID in the `Stripe-Account` header. MCP does not support OAuth for these calls.

## Related

- [[stripe]]
- [[stripe-agentic-commerce]]

## Raw Sources

- [[raw/stripe-mcp-2026-11-07|mcp · 2026-11-07]]
