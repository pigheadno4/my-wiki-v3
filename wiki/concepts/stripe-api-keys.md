---
title: "Stripe API Keys"
type: concept
category: technology
tags: [stripe, api-keys]
---

## Overview

Stripe API keys authenticate requests and determine resource access. Start with [[source-stripe-keys]] for key types and Dashboard management. See [[source-stripe-api-authentication#API keys and workload identity]] for authentication context. For single-use tokens representing sensitive information, see [[stripe-api-tokens]].

> [!warning] Contradiction
> [[source-stripe-keys-restricted-api-keys]] maps POST requests to Write when reviewing key usage. Check the exact method and path in [[source-stripe-keys-permissions-reference]]. It recommends `invoice_read` for `POST /v1/invoices/create_preview` and `invoice_write` for `POST /v1/invoices`.

## Sources

- [[source-stripe-keys]] — November 2026 API key management guide covering publishable keys for token creation, server permissions, rotation and access policies.
- [[source-stripe-keys-best-practices]] — Best practices on protecting server-side API credentials, responding to key exposure and rotating managed keys.
- [[source-stripe-keys-managed-api-keys]] — Account owner guide to hosting platform management of API keys, preview access and revocation options.
- [[source-stripe-keys-organization-api-keys]] — November 2026 guide to organization API key permissions, account targeting and request headers.
- [[source-stripe-keys-permissions-reference]] — November 7, 2026 permissions reference for restricted API keys, including v2 Account and Person Token creation and retrieval and the Connect limitation on permissions marked (Direct).
- [[source-stripe-keys-restricted-api-keys]] — Guide to restricted API key permissions, sandbox testing and migration from unrestricted server-side secret keys.

## Related

- [[stripe]]
