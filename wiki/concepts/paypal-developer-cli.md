---
title: "PayPal Developer CLI"
type: concept
category: technology
tags: [paypal, developer-tools, cli, sandbox, webhooks, checkout, vault]
---

## What can I use?

At `default-branch@2124108`, [[source-github-developer-cli|PayPal's public repository]] describes the `paypal` terminal tool but says the CLI is not yet publicly available. The reusable part is the webhook listener and local inbox. An Express 5 app on Node.js 20.15+ can use those files without installing the CLI.

| Goal | Where to start |
| --- | --- |
| Build a v6 checkout | [[source-github-v6-web-sdk-sample-integration|Direct v6 sample]]. The documented `paypal init` flow selects from nine feature IDs and uses pinned revisions, not the newest sample branch. |
| Test a saved payment | The CLI list includes one-time PayPal checkout **with** vaulting. A saved order is not a payment token. For saving **without** a purchase or paying again, see [[paypal-vault]]. |
| Inspect webhook delivery | Mount the raw-body listener before JSON parsing. The local inbox shows up to 25 sandbox or test events. A receipt is not payment confirmation. |
| Review integration code in a coding agent | [[paypal-ai-toolkit]] supplies the plugin. [[paypal-ruleshub]] supplies separate rule packs. A CLI skill-install command does not identify a particular plugin revision. |

## Test events versus payment state

An app-specific PayPal event, a Simulator delivery and a local CLI mock test different things. The latter two are accepted only in development mode. For an end-to-end sandbox check, use a real sandbox transaction and its subscription. Confirm the order or capture on the server and persist processed event IDs before relying on the result.

> [!warning] Contradiction - webhook diagnostics
> [[source-github-ai-toolkit|AI Toolkit Doctor]] expects a verification API call. The [[source-github-developer-cli|CLI listener]] verifies locally and returns HTTP 401 on failed verification. Check the actual verification path before treating the missing call as an error.

## Related

- [[paypal]], [[paypal-checkout]], [[source-github-developer-cli]], [[changelog-github-developer-cli]]
