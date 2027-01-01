---
title: "Stripe — Best practices for managing secret API keys"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/keys-best-practices"
raw_files:
  - "stripe-keys-best-practices-2026-12-29.md"
  - "stripe-keys-best-practices-2026-11-07.md"
tags: [stripe, api-keys]
---

## December 29, 2026 · Best practices for managing secret API keys

Keep Stripe secret API keys on the server and grant each key only the permissions its application component needs. Rotate an exposed or compromised secret key immediately, even without confirmed unauthorized use.

- Store secret keys in a secrets vault or use environment variables if no vault is available. Never embed them in code or client applications. Services with stable source IP addresses can restrict secret keys to those addresses.
- Rotate a managed key through the Dashboard or server platform if exposure or compromise is suspected. Stripe automatically synchronizes Dashboard rotations and Stripe-initiated expiry after detected compromise with the platform. Generally redeploy affected server applications unless the platform does so automatically.

On November 7, 2026, Stripe recommended restricted API keys and explicitly named restricted and secret keys in storage, IP restriction and incident guidance (lines 28, 34, 75–79, 83, 89–100). On December 29, 2026, Stripe described assigning permissions to individual secret keys and referred to secret keys alone in those passages (lines 28, 34, 75–79, 83, 89–100). Both captures retained least privilege, immediate rotation after exposure or compromise and the managed-key deployment guidance (lines 23, 89, 112–114). The wording change does not establish that restricted keys were discontinued.

Evidence — [[raw/stripe-keys-best-practices-2026-12-29|Best practices for managing secret API keys, December 29]] · December 29, 2026, lines 17–30, 34–42, 53–73, 75–85, 87–102, 104–114

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

Stripe’s November 7, 2026 guide covers server-side secret API key protection, least privilege and incident response. A stolen secret key can enable unauthorized charges, customer data access or integration disruption. Stripe advises immediate rotation of exposed or compromised secret or restricted keys, even without confirmed unauthorized use. The guide also explains when managed key changes synchronize automatically with hosting platforms and when applications need redeployment.

## Key takeaways and detail locators

- **Server and client boundaries** (`Best practices for managing secret API keys`, `Protect secret API keys`, `Store API keys securely`) — Keep secret keys in the server environment and use publishable keys for client-side applications. Never hard-code secret or restricted keys, even in private repositories or server-side code.
- **Storage and sharing** (`Protect secret API keys`, `Use a secrets vault`, `Set an API key as an environment variable`, `Use the API key in your code`) — The Dashboard displays a newly created secret key once. Store it immediately in the platform’s secrets vault and restrict vault access to services that need it. Use environment variables if the platform lacks a vault. Keep their values out of error pages and restrict diagnostic access. Share keys through secret-management tools, never through email, chat or support messages. Stripe says it never asks for a secret API key.
- **Prevention and monitoring** (`Protect secret API keys`) — Periodically scan source code, configuration and CI/CD pipelines using maintained Stripe patterns, including sandbox and organization keys. Reject commits containing detected keys with a pre-commit hook. Assume any sensitive key found during these audits has been exposed and compromised. Review team permissions and API request logs, check for inappropriate live-key use, practice periodic rotation and document a contingency plan.
- **Limit access** (`Customize API access with restricted API keys`, `Limit the IP addresses that can send API requests`) — Assign restricted keys with only the privileges each component or third party needs. Services with stable source IP addresses can restrict secret or restricted keys to those addresses. The guide also describes blocking requests by autonomous system number, country or common threat category.
- **Incident response** (`Handle compromised API keys`, `Respond to a key exposure or compromise`) — Exposure means a key became visible somewhere unintended. Compromise means there is evidence of unauthorized use. Treat any exposure as a potential compromise and rotate the secret or restricted key immediately, even if nobody is known to have seen it. The guide directs affected users to Stripe’s linked support procedure for further response instructions.
- **Stripe intervention** (`Proactive protection for Stripe keys`) — When Stripe detects an exposed secret or restricted key, it notifies the user and requests rotation. In some cases Stripe proactively deactivates the key and reports its actions. Detection is not guaranteed.
- **Managed key custody** (`Managed API keys`) — Some server platforms or hosting providers handle provisioning and rotation, retain the keys and supply them to server-side code. The Dashboard lists managed keys without revealing their full values. If the platform supplies them through environment variables and supports sensitive marking, mark those variables as sensitive.
- **Managed key rotation and deployment** (`Managed API keys`) — If exposure or compromise is suspected, rotate the managed key through the Stripe Dashboard or server platform. Stripe automatically synchronizes with the platform when the user rotates the key in the Dashboard or when Stripe detects compromise and expires the key. After a managed key changes, generally redeploy the affected server-side applications unless the platform redeploys them automatically.

## Related

- [[stripe]]
- [[stripe-api-keys]]
- [[source-stripe-api-authentication#API keys and workload identity]]

## Raw Sources

- [[raw/stripe-keys-best-practices-2026-12-29|December 29, 2026 · Best practices for managing secret API keys]]

- [[raw/stripe-keys-best-practices-2026-11-07|keys-best-practices · 2026-11-07]]
