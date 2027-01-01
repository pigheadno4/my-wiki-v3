---
title: "Stripe — Restricted API keys"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/keys/restricted-api-keys"
raw_files:
  - "stripe-keys-restricted-api-keys-2026-12-29.md"
  - "stripe-keys-restricted-api-keys-2026-11-07.md"
tags: [stripe, api-keys]
---

## December 29, 2026 · Restricted API keys

Stripe’s December 29, 2026 guide directs users to **Create secret key** and then template or custom permissions to limit server-side access. Stripe calls restricted keys secret keys for new users, and choosing full access creates an unrestricted key.

- Review inherited or template permissions. Only a zero-permission start defaults every resource to **None**. Complete two-factor verification and save the key immediately because you can’t retrieve it later. Isolate elevated-risk permissions in dedicated keys and prefer **Read** where possible. Some identity-data permissions require an IP allowlist and cannot share a key with other permissions.
- Test in a sandbox, check request and application logs, then create a separate live key with matching permissions. A permission error might omit the missing permission. For Accounts v2, assign read or write access for each configuration used. Verify live operation and confirm the old key is unused in its logs before expiring it.

> [!warning] Contradiction
> This guide maps `POST` to **Write**. The earlier wiki comparison recorded `invoice_read` for `POST /v1/invoices/create_preview` and `invoice_write` for `POST /v1/invoices` in Stripe’s permissions reference. Check the exact endpoint before granting access.

November 7, 2026 used **Create restricted key**, described an invalid request error that identified missing permissions and advised rotation or expiration after sandbox confidence, with up to 7 days of delayed expiration (lines 9, 35–45, 92, 104). December 29, 2026 uses **Create secret key**, clarifies permission defaults, describes permission errors that may omit details, adds Accounts v2 and elevated-risk guidance, and directs readers to verify live operation and old-key inactivity before expiration (lines 9–13, 39–50, 98–102, 114, 120–132). Both describe sandbox testing and a separate live key with matching permissions (November lines 53–59, 90, 94–100 and December lines 58–65, 96, 104–110).

Evidence — [[raw/stripe-keys-restricted-api-keys-2026-12-29|Restricted API keys, December 29]] · December 29, 2026 lines 9–13, 37–50, 58–80, 88–114, 120–132, 171–173

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

Stripe’s November 7, 2026 guide explains how restricted API keys limit server-side access to selected Stripe resources. It recommends restricted keys over unrestricted secret keys, especially for AI agents, and describes how to migrate through sandbox testing before deploying a live key.

## Key takeaways and detail locators

- **What is a restricted API key?** Restricted keys begin with `rk_live_` or `rk_test_`. All Stripe APIs support them. A compromised key exposes only its assigned permissions, but Stripe advises protecting it as carefully as a secret key.
- **Create a restricted API key** — The Dashboard offers preconfigured permissions or a start with no permissions. The guide lists **None** as the default for each resource, while duplicated keys inherit the original permissions. Connect users can also select permissions for connected-account access. Complete two-factor verification and save the key value immediately because it cannot be retrieved later.
- **Migrate from a secret key to a restricted key** — Restricted keys replace secret keys in server code without changing how the key is supplied. The migration guide starts with a sandbox key that has no permissions.
- **Review the secret key’s API usage** — Review code, third-party integrations and successful requests in the secret key’s logs. Map `GET` to **Read** and `POST` or `DELETE` to **Write**. Write access includes read access to the same resource.
- **Review the restricted key’s request logs for errors and adjust permissions** — Test in staging with the sandbox key, inspect request and application logs, adjust permissions and repeat the tests. Insufficient permissions produce an invalid request error with a response message identifying the permissions to add.
- **Start with broad permissions, then remove what you don’t need** — An alternative sandbox approach grants broad permissions for relevant categories, tests every component that uses Stripe APIs and removes excess permissions after reviewing usage.
- **Create a live-mode restricted key** and **Configure your production environment to use the restricted key** — Create a separate live key with the tested sandbox permissions and configure production to use it.
- **Retire the old secret key** — Once confident in sandbox testing, rotate or expire the old secret key in the Dashboard to prevent future use. Delayed expiration allows up to 7 days to revert to the old key.
- **Use one restricted key per service or use case** — Stripe recommends a separate key with only the permissions each service needs to limit the impact of a compromise.

> [!warning] Contradiction
> This guide maps POST requests to Write when reviewing key usage. Check the exact method and path in [[source-stripe-keys-permissions-reference]]. It recommends `invoice_read` for `POST /v1/invoices/create_preview` and `invoice_write` for `POST /v1/invoices`.

## Related

- [[stripe]]
- [[stripe-api-keys]]
- [[source-stripe-api-authentication#API keys and workload identity]]

## Raw Sources

- [[raw/stripe-keys-restricted-api-keys-2026-12-29|December 29, 2026 · Restricted API keys]]

- [[raw/stripe-keys-restricted-api-keys-2026-11-07|keys/restricted-api-keys · 2026-11-07]]
