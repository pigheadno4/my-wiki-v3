---
title: "Stripe — Managed API keys for app developers"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/api-authentication/managed-api-keys"
raw_files:
  - "stripe-stripe-apps-api-authentication-managed-api-keys-2026-12-29.md"
  - "stripe-stripe-apps-api-authentication-managed-api-keys-2026-11-07.md"
tags: [stripe, apps]
---

## December 29, 2026 · Managed API keys

The December 29, 2026 Stripe Apps preview guide describes how an approved app can create, rotate and expire API keys for users without asking them to copy secret keys. Users can immediately expire managed keys in the Dashboard or choose whether to keep or expire them when uninstalling the app.

- Request preview access by email, add `api_key_write` to the manifest and submit the app for explicit approval even if an earlier version was approved. Creation requires standard installation, user authorization and the permission grant. Live mode also requires an activated user account. Authenticate with the app’s unrestricted key or a restricted key with the `api_key_write` Connect permission and send the user’s account ID in `Stripe-Context`.
- Live mode secret tokens require a PEM-encoded RSA public key. The Node.js 22 or later example uses `jose` as an ECMAScript module, specifies at least 2048 bits and advises secure private-key storage. Publishable tokens are plaintext and do not support encryption. Use Connect webhooks to receive creation, update, rotation and expiration events on connected accounts. Account webhooks cannot receive them.

On November 7, 2026, the prose named RSA-OAEP and AES-256-GCM while the Node.js example used `RSA-OAEP-256` (L62, L122). On December 29, 2026, the prose explicitly specified JWE `alg` as `RSA-OAEP-256` and `enc` as `A256GCM`, resolving the ambiguity without changing the example’s private-key import (L62, L122). Both creation examples changed from `2026-10-28.preview` and `{{CONTEXT_ID}}` to `2026-12-16.preview` and `{{CONTEXT}}`. Both captures identified the user’s account ID as the header value and used `POST /v2/iam/api_keys` (November 7 and December 29, L60, L95–100, L131–136).

Evidence — [[raw/stripe-stripe-apps-api-authentication-managed-api-keys-2026-12-29|Managed API keys, December 29]] · December 29, 2026, L11–30 for access and user controls, L40–60 for approval and account context, L62–144 for encryption and creation examples, L146–159 for Connect events.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Stripe Apps developer guide described a preview in which approved apps could create, rotate and expire API keys on behalf of their users without requiring users to copy secret keys manually.

## Key takeaways and detail locators

- The guide invited developers to request preview access by email. Developers had to add `api_key_write` to the app manifest and submit the app for explicit Stripe approval, even if earlier versions had been approved. Key creation required standard installation, user authorization and the permission grant. Live mode keys also required an activated user account. (L11–20, L40–54)
- The restricted API key comparison described plaintext delivery to users for user-managed keys and ciphertext delivery directly to apps for app-managed keys. Users could immediately expire managed keys in the Dashboard without uninstalling the app or choose whether to keep or expire them on uninstall. (L23–30)
- Requests used the app’s unrestricted key or a restricted key with the `api_key_write` Connect permission. The user’s account ID went in `Stripe-Context`. Both creation examples used `POST /v2/iam/api_keys` with `Stripe-Version: 2026-10-28.preview` and specified `secret_key` or `publishable_key` in the JSON body. (L58–60, L92–113, L128–138)
- Live mode secret tokens required a PEM-encoded RSA public key. The prose described JWE with `RSA-OAEP` and `AES-256-GCM`, while the Node.js example imported the private key with `RSA-OAEP-256`. The example required Node.js 22 or later and `jose` as an ECMAScript module, specified a minimum 2048-bit RSA key pair and advised secure private-key storage. Publishable tokens were returned in plaintext and did not support encryption. (L62–90, L115–144)
- The guide required Connect webhooks for key lifecycle events because they occurred on connected accounts. Account webhooks could not receive them. The table listed creation, update, rotation and expiration events and linked to event definitions with the `2025-11-17.preview` query selector. (L146–159)

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-api-authentication-managed-api-keys-2026-12-29|December 29, 2026 · Managed API keys]]

- [[raw/stripe-stripe-apps-api-authentication-managed-api-keys-2026-11-07|stripe-apps/api-authentication/managed-api-keys · 2026-11-07]]
