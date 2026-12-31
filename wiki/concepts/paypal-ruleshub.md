---
title: "PayPal RulesHub"
type: concept
category: technology
tags: [paypal, developer-tools, agent-skills, checkout, migration, vault]
---

## What RulesHub supplies

[[paypal-ai-toolkit]] routes a developer's question to a skill or an external example. **RulesHub** supplies seven collections of instructions, field mappings and snippets for coding assistants. It does not load a checkout SDK, process a payment or establish which features a merchant can use. Its CLI can change global and project instructions. Inspect the files directly when researching an integration.

## Choosing a starting point

| Question | Rule pack | What to check independently |
| --- | --- | --- |
| One-time PayPal or Venmo, authorization, capture or refund | Standard Checkout | [[paypal-checkout]] and the SDK version. A one-time Venmo example is not a vaulting guide. |
| Card Fields, 3DS, wallets or guest checkout | Expanded Checkout | [[paypal-expanded-checkout]] and [[paypal-fastlane]]. Distinguish a typed server SDK request from JSON sent to REST. |
| Braintree or a platform with multiple sellers | Enterprise Checkout | Compare [[paypal-braintree-integration]] with the multiparty orders in [[source-github-ruleshub]]. A gateway nonce is not a PayPal vault ID. |
| US financing buttons versus promotional messages | BNPL US | [[paypal-pay-later]]. Check eligibility before using method details. |
| Migrating legacy APIs or browser code | NVP/SOAP to REST, v4 to v6, or v5 to v6 | Identify the original API and intended outcome. [[paypal-vault|Saving a method]] does not create a [[paypal-subscriptions|subscription]]. |

## Checking a suggestion

At `f46b10a`, pack examples disagree on SDK initialization, callback placement, saved-payment identifiers and wallet availability. Use the [[source-github-ruleshub|versioned discrepancy notes]] before adapting a snippet. Check [[source-github-paypal-js]] for what a package declares and [[source-github-v6-web-sdk-sample-integration]] for how PayPal's example uses it. Neither proves a hosted rollout or a particular account's eligibility.

## Related

- [[paypal]], [[ai-developer-tools]], [[source-github-paypal-js]], [[source-github-ai-toolkit]]
- [[source-github-ruleshub]], [[changelog-github-ruleshub]]
