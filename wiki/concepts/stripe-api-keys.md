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

## December 2026 documentation

- [[source-stripe-billing-secret-keys#December 29, 2026 · Use a Stripe API key with Metronome|Use a Stripe API key with Metronome]] — Stripe’s December 29, 2026 guide to creating a linked Metronome account with a Stripe sandbox secret key and activating production access beyond customer listing.

- [[source-stripe-keys-permissions-reference#December 29, 2026 · API permissions reference|API permissions reference]] — December 29, 2026 Stripe secret API key permissions reference by request and Accounts v2 configuration, including Connect restrictions.

- [[source-stripe-keys#December 29, 2026 · API keys|API keys]] — December 29, 2026 Stripe API keys guide to client and server credentials, secret key scope, permissions, live-mode setup and access policies.
- [[source-stripe-keys-restricted-api-keys#December 29, 2026 · Restricted API keys|Restricted API keys]] — Stripe’s December 2026 guide to creating restricted server-side API keys, reviewing elevated-risk permissions and retiring an unrestricted key after live verification.
- [[source-stripe-keys-best-practices#December 29, 2026 · Best practices for managing secret API keys|Best practices for managing secret API keys]] — Stripe’s December 2026 guide to server-side secret key permissions, exposure response and managed key rotation.
- [[source-stripe-keys-organization-api-keys#December 29, 2026 · Organization API keys|Organization API keys]] — December 2026 Stripe guide to choosing organization API key permissions and setting request version and account context.
- [[source-stripe-keys-managed-api-keys#December 29, 2026 · Managed API keys|Managed API keys]] — Stripe’s December 2026 account owner guide to hosting platform managed API keys, additional self-managed keys and revocation.
