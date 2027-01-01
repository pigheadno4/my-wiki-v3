---
title: "Stripe Projects and the Provisioning API"
type: concept
category: technology
tags: [stripe, projects, cli, provisioning]
---

## Overview

Stripe Projects lets developers provision third-party services and sync credentials from the command line. The November 7, 2026 guides also describe an allowlisted private preview of the Provisioning API for platforms managing resources for authorized tenants. See [[source-stripe-cli-projects]] for the terminal workflow and [[source-stripe-provisioning]] for platform access and responsibilities.

## Where provisioning credentials go

[Stripe AI at `335fe82`](../sources/stripe/github/source-github-ai.md) separates hosted provisioning through MCP (Stripe holds secrets; deployments reference the resources) from local `stripe projects` commands (credentials are pulled onto the machine). The local guide requests permission before installing or upgrading the CLI or installing the Projects plugin. This distinction concerns where secrets go, not whether a particular account can provision a service. See [[stripe-agent-skills]].

## Sources

- [[source-stripe-cli-projects#November 2026 · projects]] — November 2026 Projects CLI guide covering agent and template setup, credential management, production configuration and per-provider spending limits.

> [!warning] Contradiction
> The November 7, 2026 guides disagreed on whether to commit `.projects/state.local.json`. Neither established which instruction applied to a particular plugin version. See [[source-stripe-cli-projects#November 2026 · projects]].

- [[source-stripe-projects-facilitator-countries]] — November 7, 2026 Projects reference covering facilitator countries, indirect tax responsibilities, and the Singapore exception.
- [[source-stripe-cli-projects#November 2026 · projects/paid-tier-countries]] — November 2026 Stripe Projects paid-tier country reference grouped by region.
- [[source-stripe-projects-provider-intake]] — Provider intake guide covering initial Stripe Projects priorities, collaboration expectations and email submission requirements.
- [[source-stripe-projects-templates]] — Contributor guide to Stripe Projects build templates, registry manifests, local testing, guided selection and provisioning recovery.
- [[source-stripe-provisioning]] — Private-preview platform integration guide covering connected-account authorization, provider billing, resource lifecycles, credential handling and recovery under `2026-09-30.preview`.

## Related

- [[stripe-cli]]
- [[stripe-apps]]
- [[stripe]]

## December 2026 documentation

- [[source-stripe-cli-projects#December 29, 2026 · Stripe Projects CLI|Stripe Projects CLI]] — December 29, 2026 Stripe Projects CLI guide covering service removal, credential cleanup, non-interactive confirmations and coding agent setup.

- [[source-stripe-provisioning#December 29, 2026 · Integrate the Provisioning API into your platform|Integrate the Provisioning API into your platform]] — Stripe Provisioning API platform guide for `2026-12-16.preview` covering live-only resource creation and linking, connected-account readiness and billing.
