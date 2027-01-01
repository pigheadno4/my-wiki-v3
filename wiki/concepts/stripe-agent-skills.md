---
title: "Stripe skills for coding agents"
type: concept
category: technology
tags: [stripe, agent-skills, developer-tools]
---

## Repository guidance at `335fe82`

The [Stripe AI snapshot](../sources/stripe/github/source-github-ai.md) distinguishes marketplace installs from the repository's `stripe@stripe-marketplace` channel, which follows `main`. Choose one channel to avoid duplicate skills or MCP servers. The six provider plugins have independent versions. The skill's `2026-12-16.endive` label is not an account's configured API version.

- The checkout and billing references match November. The revised Connect recommendations conflict with the general Connect guide on Express direct charges; see [[stripe-accounts-v2]].
- [[stripe-projects]] distinguishes hosted resource references from local credentials. For payment discovery versus execution, see [[stripe-agentic-commerce]].

> [!warning] Contradiction
> The README still advertises benchmarks, but `335fe82` no longer contains the benchmark tree. Use the [retained history](../sources/stripe/github/changelog-github-ai.md) for the earlier checkout exercises.
