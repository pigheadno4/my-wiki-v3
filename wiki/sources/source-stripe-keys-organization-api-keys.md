---
title: "Stripe — Organization API keys"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/keys/organization-api-keys"
raw_files:
  - "stripe-keys-organization-api-keys-2026-12-29.md"
  - "stripe-keys-organization-api-keys-2026-11-07.md"
tags: [stripe, api-keys]
---

## December 29, 2026 · Organization API keys

Use one Stripe organization secret key for operations across multiple member accounts or on the organization itself. Choose resource-specific read or write permissions at creation and use an account-level key for single-account access.

- Protect every `sk_org` key as a secret, regardless of permissions. Send it as a bearer token in `Authorization`. Every request requires `Stripe-Version`, which Stripe SDKs set automatically. For account-specific requests, set `Stripe-Context` to the standalone account ID or the platform ID followed by `/` and the connected account ID.
- Organizations cannot accept payments and have no publishable keys. An organization key can create a `PaymentIntent` for a member account, but client-side operations require that account’s existing publishable key.

On November 7, 2026, the header rules limited `Stripe-Context` to account-specific requests, but the closing instruction suggested context was always required (lines 25–26, 40–41, 66). On December 29, 2026, the closing instruction makes that condition explicit and retains the API version requirement for every request (lines 42–43, 68–70). The guide also clarifies permission selection at creation and the choice of organization or account keys on the organization’s API keys page (November 7, lines 13–19, December 29, lines 13–21).

Evidence — [[raw/stripe-keys-organization-api-keys-2026-12-29|Organization API keys, December 29]] · Behavior, lines 19–28. Security considerations, lines 32–34. Use organization API keys, lines 38–43 and 56–72.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-keys-organization-api-keys-2026-12-29|December 29, 2026 · Organization API keys]]

- [[raw/stripe-keys-organization-api-keys-2026-11-07|keys/organization-api-keys · 2026-11-07]]
