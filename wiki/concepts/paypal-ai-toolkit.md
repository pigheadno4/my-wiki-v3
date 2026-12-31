---
title: "PayPal AI Toolkit"
type: concept
category: technology
tags: [paypal, developer-tools, agent-skills, mcp, checkout, sandbox]
---

## Which PayPal tool do I need?

**PayPal AI Toolkit** helps a developer build and diagnose a payment integration in a coding agent. The plugin supplies written guidance and a connection to PayPal's sandbox. It is not the library that runs in the merchant's checkout. See [[source-github-ai-toolkit]] and [[changelog-github-ai-toolkit]] for the pinned version.

| Goal | Starting point |
| --- | --- |
| Review checkout code, diagnose a decline or plan a migration | The plugin's best-practices and routing skills. Identify the gateway, Web SDK version and wrapper package first. |
| Check the rule pack or snippet referenced by the router | [[paypal-ruleshub]] is a separate repository. Its Standard pack contains the dedicated Venmo walkthrough even though the router points to Expanded. |
| Test a webhook listener outside the coding agent | [[paypal-developer-cli]] provides reusable Express assets. The listener verifies locally, so Doctor's check for a REST verification call does not apply to it. See [[source-github-developer-cli]]. |
| Perform a supported sandbox API operation | The plugin's PayPal MCP connection. Its credentials are distinct from the merchant application's server credentials. |
| Build a custom agent into an application | [[source-paypal-agent-toolkit]] covers the separate TypeScript and Python libraries. |
| Accept purchases from shopping assistants | [[agentic-commerce]] covers Store Sync and Agent Ready. Installing a coding plugin does not enable those services. |

## Reading a diagnostic

At `default-branch@89ac03f`, Claude Code and Cursor expose five commands. Codex uses the skills and sandbox tools through natural language. IBM Bob uses a separate OAuth connection. The Claude edit hook offers reminders, not a pass/fail review. A sandbox order created by a diagnostic is not a test of the merchant's capture path.

For [[paypal-checkout]], distinguish v5 button methods from v6 session options and check the exact package in [[source-github-paypal-js]]. For [[paypal-fastlane]], identify the gateway before choosing how to charge the token. For [[paypal-vault]], check the payment source and purchase timing separately. The toolkit's one-time web Venmo example says nothing about native SDK vaulting.

> [!info] Evolving
> The plugin routes some questions to external RulesHub snippets. Their contents, the tools available to a particular account and the hosted SDK runtime are not pinned by the plugin commit. See [[source-github-ai-toolkit]] for discrepancies and the retained references.

> [!warning] Contradiction - following a routed snippet literally
> The v6 reference in the toolkit distinguishes a Promise from a function in the second argument to `start()`. The [[source-github-ruleshub|v5 upgrade pack at f46b10a]] shows both. Its function form also disagrees with the retained core 12 types. This is distinct from putting a creation callback in session options.

## Related

- [[paypal]], [[ai-developer-tools]], [[source-paypal-ai-developer-tools]]
