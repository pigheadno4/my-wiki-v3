---
title: "Stripe — Managed API keys"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/keys/managed-api-keys"
raw_files:
  - "stripe-keys-managed-api-keys-2026-12-29.md"
  - "stripe-keys-managed-api-keys-2026-11-07.md"
tags: [stripe, api-keys]
---

## December 29, 2026 · Managed API keys

Some hosting platforms automatically create and configure Stripe API keys when account owners install their integration. Owners can’t reveal managed keys but can expire them at any time.

- Account owners remain responsible for securing managed keys on their servers. If the platform delivers keys through environment variables, keep debugging features and error messages from exposing them.
- Expiring a key on the Dashboard’s API keys tab immediately revokes access through that key without removing the integration. When uninstalling the app, owners can expire the keys immediately or keep them active under their responsibility until they expire them.

For additional keys that account owners manage themselves, Stripe recommended restricted API keys on 2026-11-07 (line 15) and recommended creating secret keys with permissions on 2026-12-29 (line 15). Both captures retained the same managed key visibility, preview request and revocation guidance (lines 15, 26–28 and 40–43 in both).

Evidence — [[raw/stripe-keys-managed-api-keys-2026-12-29|Managed API keys, December 29]] · Managed API keys, lines 9–15 and 19–24. Preview request, lines 26–28. Revoke managed key access, lines 40–43.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This guide explains how some hosting platforms can create and manage Stripe API keys on behalf of account owners who install their integrations. The platform handles key setup and lifecycle management, while the account owner remains responsible for securing the keys and can revoke access at any time.

## Key takeaways and detail locators

- The guide addresses account owners using hosting integrations. It directs Stripe App developers to separate documentation for managing keys on behalf of their users (Managed API keys, lines 9–11).
- The platform creates keys through the API, receives them directly and configures them automatically. With unmanaged keys, the account owner creates and copies them in the Dashboard, configures them in the platform and controls rotation and expiration (Managed API keys, lines 17–24).
- Managed keys appear on the Dashboard’s API keys tab under the managing platform’s name. Account owners can’t reveal them. Stripe recommends creating restricted API keys if owners need additional keys they can manage themselves (Managed API keys, line 15).
- Account owners must secure managed keys in their server environment. If the platform supplies keys through environment variables, avoid exposing debugging features or error messages that could reveal those variables (Managed API keys, line 13).
- The guide invites readers to submit an email address to request preview access (Request to join the preview for managed API keys., lines 26–28).
- Expiring a managed key from its overflow menu on the API keys tab immediately revokes the platform’s access through that key and leaves the integration installed (Revoke managed key access, line 42).
- When uninstalling the platform’s app, account owners can expire managed keys immediately or retain them. Retained keys remain active and are the account owner’s responsibility until the owner expires them on the API keys tab (Revoke managed key access, line 43).

## Related

- [[stripe]]
- [[stripe-api-keys]]
- [[source-stripe-api-authentication#API keys and workload identity]]

## Raw Sources

- [[raw/stripe-keys-managed-api-keys-2026-12-29|December 29, 2026 · Managed API keys]]

- [[raw/stripe-keys-managed-api-keys-2026-11-07|keys/managed-api-keys · 2026-11-07]]
