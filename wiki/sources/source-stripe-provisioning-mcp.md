---
title: "Stripe — Provision and deploy apps with AI agents"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-agent-skills]
canonical_url: "https://docs.stripe.com/provisioning/mcp"
raw_files:
  - "stripe-provisioning-mcp-2026-12-29.md"
---

## December 29, 2026 · Provision and deploy apps with AI agents

Stripe’s December 29, 2026 guide explains how agents use Stripe MCP to provision third-party services, deploy apps to Vercel, attach custom domains and manage billing. Stripe stores service credentials and uses them for supported operations without exposing them to the agent.

- Agent builders can install the `stripe-projects` skill for provisioning guidance. Stripe Projects names the separate CLI workflow. The Dashboard is read-only for provisioning management.
- Users connect their intended live-mode account and grant provisioning write access. The agent checks exposed operations and account eligibility. If setup is incomplete, the user finishes it and the agent rechecks the account. Sandbox API keys can still be provisioned from the live account.
- Deployment requires local files and a shell. Keep source files in persistent storage, exclude secrets from the ZIP and use only approved `value_from` mappings. Default to preview unless the user requests production or a custom domain or production-only mapping requires it. Preview variables persist and preview URLs may require login.
- Obtain user approval for payments, paid usage, terms, destructive actions and live-site changes. Free plans need no payment method. For paid services, users enter payment details on a Stripe-hosted page. Verify requested changes against the payment profile.
- Poll resources to `complete`, artifacts to `ready` and executions to a terminal state. Retrieve the known object after an uncertain write before considering a retry. Verify the newest deployment URL and any database-backed path before reporting success.
- Unlinking deletes the provider connection and stored tokens but leaves the provider account and infrastructure intact. Resource changes fail until relinking. Removing a resource deletes provider infrastructure and requires approval.

Evidence — [[raw/stripe-provisioning-mcp-2026-12-29|Provision and deploy apps with AI agents, December 29]] · December 29, 2026, lines 15–48 for agent setup, skill and billing, 63–115 for MCP operations, safeguards and eligibility, 117–147 for planning and service creation, 149–231 for artifact upload, deployment, domains and verification, 233–275 for payment profiles, provider accounts, approvals and polling, 277–326 for configuration and bundle limits, and 328–355 for errors and handoff.

## Related

[[stripe]] · [[stripe-agent-skills]]

## Raw Sources

- [[raw/stripe-provisioning-mcp-2026-12-29|December 29, 2026 · Provision and deploy apps with AI agents]]

