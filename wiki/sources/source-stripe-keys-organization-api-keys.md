---
title: "Stripe — Organization API keys"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/keys/organization-api-keys"
raw_files:
  - "stripe-keys-organization-api-keys-2026-11-07.md"
tags: [stripe, api-keys]
---

## Overview

The November 7, 2026 guide explains how organizations with multiple Stripe business accounts can manage a single secret API key in the organization Dashboard, access resources across member accounts and restrict read or write permissions to specific resources.

## Key takeaways and detail locators

- All organization keys use the `sk_org` prefix regardless of permissions. There is no `rk_org` prefix. Organization keys support sandboxes and live mode. (Behavior)
- Protect organization keys with the same precautions as restricted or secret keys. Stripe advises using them only for operations across multiple accounts or on the organization itself and avoiding them for single-account access. (Security considerations)
- The guide describes sending the key as a bearer token in the `Authorization` header. Every request requires `Stripe-Version`. Stripe SDKs set the API version automatically. (Use organization API keys)
- Requests targeting a specific account require `Stripe-Context`. The guide uses the account ID for a standalone account and the platform ID followed by a slash and the connected account ID for a platform’s connected account. (Behavior and Use organization API keys)
- Organizations cannot accept payments and have no publishable keys. An organization key can create a PaymentIntent for any account in the organization. Client-side operations require existing account-specific publishable keys. (Use organization API keys)

## Related

- [[stripe]]
- [[stripe-api-keys]]
- [[source-stripe-api-authentication#API keys and workload identity]]

## Raw Sources

- [[raw/stripe-keys-organization-api-keys-2026-11-07|keys/organization-api-keys · 2026-11-07]]
