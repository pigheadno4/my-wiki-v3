---
title: "Stripe Projects and the Provisioning API"
type: concept
category: technology
tags: [stripe, projects, cli, provisioning]
---

## Where provisioning credentials go

[Stripe AI at `335fe82`](../sources/stripe/github/source-github-ai.md) separates hosted provisioning through MCP (Stripe holds secrets; deployments reference the resources) from local `stripe projects` commands (credentials are pulled onto the machine). The local guide requests permission before installing or upgrading the CLI or installing the Projects plugin. This distinction concerns where secrets go, not whether a particular account can provision a service. See [[stripe-agent-skills]].
