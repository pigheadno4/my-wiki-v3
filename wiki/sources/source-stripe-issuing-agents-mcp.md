---
title: "Stripe Issuing card creation with MCP"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/agents/mcp"
raw_files:
  - "stripe-issuing-agents-mcp-2026-12-29.md"
  - "stripe-issuing-agents-mcp-2026-11-07.md"
tags: [stripe, issuing, mcp, agents]
---

## December 29, 2026 · Create Issuing cards with Stripe MCP

For eligible accounts with access to Stripe MCP’s Issuing create methods, an authorized agent can create a cardholder and issue a physical or virtual card. After issuance, choose a supported payment path and configure spend controls. Card creation does not automatically approve purchases or replace real-time authorization.

- Enable client tool approval to review writes before execution. Use `stripe_api_search` and `stripe_api_details` to find and inspect methods, then `stripe_api_write` to run them. Creating a cardholder requires `Issuing Cardholders: Write` and genuine terms acceptance when applicable. Creating a card for an existing cardholder requires `Issuing Cards: Write`. Review the request before activation.
- Grant only needed permissions per account or sandbox. OAuth refresh tokens expire 14 days from initial authorization even if refreshed. Reconnect and reauthorize at expiry. Use a restricted agent API key for independent, persistent access. Session revocation affects only the account or organization and environment in view.

November 7, 2026 tied payment setup to allowing agent purchases and described OAuth consent without an expiry interval (lines 11, 135–140). December 29, 2026 directs readers to choose a supported payment path and configure spend controls after issuance and documents a fixed 14-day OAuth session limit from initial authorization (lines 11, 153–160). Codex authentication instructions are more explicit and Muse setup is newly illustrated (November lines 71–90, 116–120, December lines 71–95, 122–136). Issuing eligibility, write permissions and purchase authorization boundaries remain unchanged (November lines 169–192, December lines 189–212).

Evidence — [[raw/stripe-issuing-agents-mcp-2026-12-29|Create Issuing cards with Stripe MCP, December 29]] · December 29, 2026 lines 9–11, 71–95, 122–136, 149–185 and 189–212

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The hosted [[stripe|Stripe]] Model Context Protocol server can create an Issuing Cardholder and issue a physical or virtual Card for eligible accounts with access to Issuing create methods and the required permissions. Card creation does not itself give an agent a payment path or approve purchases. See [[stripe-issuing#Cardholders and cards|Issuing Cardholders and Cards]] and [[source-stripe-issuing-agents|supported agent payment paths and controls]] (raw lines 7–13 and 179–192).

## Access and session scope

OAuth delegates access on behalf of a Stripe user. Consent allows permissions for one or more live accounts or sandboxes, separately by environment. A restricted agent API key is for independent persistent access, with client-specific examples using an environment variable rather than placing the key on the command line. The capture gives setup paths for Cursor, Claude Code/Desktop, Codex, ChatGPT, VS Code and other clients. A managed network can block external MCP access, and a Team or Enterprise workspace owner must add the Claude connector for members to connect (raw lines 13–142). See [[source-stripe-building-with-ai#Key Takeaways|general Stripe AI tooling]].

Dashboard administrators can configure team MCP access separately for live mode and sandboxes. Users can revoke their own OAuth sessions. Administrators with team-member-management permission can revoke other users' sessions. Revocation covers only the current account or organization and environment, so it leaves unrelated account scopes active (raw lines 144–167).

## Create operations and approvals

Discover the method with `stripe_api_search`, inspect inputs with `stripe_api_details`, and execute an authorized write with `stripe_api_write`. The guide exposes the create methods through those shared tools. Configure client approval for writes, supply genuine applicable Cardholder terms acceptance, configure spend controls, and review the request before activating a card (raw lines 169–188).

| Method | Required permission |
| --- | --- |
| [[source-stripe-api-issuing-cardholders-create#Overview\|Create a Cardholder]] | `Issuing Cardholders: Write` |
| [[source-stripe-api-issuing-cards-create#Overview\|Create a Card for an existing Cardholder]] | `Issuing Cards: Write` |

Read methods have separate availability and permission requirements. Creating a card through MCP leaves the real-time authorization integration and its decisions to the separate Issuing flow (raw lines 183–192).

## Raw Sources

- [[raw/stripe-issuing-agents-mcp-2026-12-29|December 29, 2026 · Create Issuing cards with Stripe MCP]]

- [[raw/stripe-issuing-agents-mcp-2026-11-07|November 7, 2026 capture]]
