---
title: "Stripe — Skills for agents"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/skills"
raw_files:
  - "stripe-skills-2026-11-07.md"
tags: [stripe, agent-skills]
---

## Overview

The November 7, 2026 guide described how to install and maintain Stripe’s reusable integration guidance for AI coding agents through the recommended plugin or a manual installation.

## Key takeaways and detail locators

- The recommended plugin configured the Stripe MCP server, installed skills and kept them updated. The guide used `npm install -g @stripe/cli@latest` followed by `stripe agent setup` to detect agents and run the applicable commands (L11–20).
- Manual installation used `npx skills add https://docs.stripe.com`. Users had to run `npx skills update -y` regularly because manually installed skills did not update automatically (L22–30).
- Access to live Stripe account data required separate Stripe MCP server setup on the manual path. Users had to configure and maintain MCP and skills separately. Together they offered capabilities similar to the plugin, excluding vendor-specific features such as lifecycle hooks (L32).
- The guide linked to the skills index page at `https://docs.stripe.com/.well-known/skills/index.json.md` (L36). If `npx skills` was unavailable, users could fetch the machine-readable index with curl from `https://docs.stripe.com/.well-known/skills/index.json` and download each skill and its related files using their paths under `https://docs.stripe.com/.well-known/skills/` (L38).

## Related

- [[stripe]]
- [[stripe-agent-skills]]

## Raw Sources

- [[raw/stripe-skills-2026-11-07|skills · 2026-11-07]]
