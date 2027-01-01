---
title: "Stripe skills for coding agents"
type: concept
category: technology
tags: [stripe, agent-skills, developer-tools]
---

## Overview

Stripe skills provide reusable instructions for coding agents building Stripe integrations. The November 7, 2026 guide describes installation and updates.

## Repository guidance at `335fe82`

The [Stripe AI snapshot](../sources/stripe/github/source-github-ai.md) distinguishes marketplace installs from the repository's `stripe@stripe-marketplace` channel, which follows `main`. Choose one channel to avoid duplicate skills or MCP servers. The six provider plugins have independent versions. The skill's `2026-12-16.endive` label is not an account's configured API version.

- The checkout and billing references match November. The revised Connect recommendations conflict with the general Connect guide on Express direct charges; see [[stripe-accounts-v2]].
- [[stripe-projects]] distinguishes hosted resource references from local credentials. For payment discovery versus execution, see [[stripe-agentic-commerce]].

> [!warning] Contradiction
> The README still advertises benchmarks, but `335fe82` no longer contains the benchmark tree. Use the [retained history](../sources/stripe/github/changelog-github-ai.md) for the earlier checkout exercises.

## Sources

- [[source-stripe-skills]] — November 7, 2026 guide to plugin and manual installation, skill updates, MCP setup and curl downloads for coding agents.

## Related

- [[stripe-cli]]
- [[stripe-api-operations]]
- [[stripe]]

## December 2026 documentation

- [[source-stripe-provisioning-mcp#December 29, 2026 · Provision and deploy apps with AI agents|Provision and deploy apps with AI agents]] — December 29, 2026 Stripe MCP guide to the `stripe-projects` skill, eligible live-account provisioning and Vercel deployment, with production required for custom domains.
