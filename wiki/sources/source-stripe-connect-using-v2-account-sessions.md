---
title: "Stripe — Use the Account Sessions v2 API"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-connect-embedded-components]
canonical_url: "https://docs.stripe.com/connect/using-v2-account-sessions"
raw_files:
  - "stripe-connect-using-v2-account-sessions-2026-12-29.md"
---

## December 29, 2026 · Use the Account Sessions v2 API

Stripe Connect platforms can request access to Account Sessions v2 to provide embedded components for v2 connected accounts. Component availability depends on the account’s configurations and each component’s prerequisites.

- Specify the connected account and enable components in `components`. For any account with the `merchant` configuration, including one with additional configurations, set permissions in top-level `scopes`. A shared scope applies across all enabled components that use it.
- Use the v1 feature mapping when migrating. V2 does not allow individual component feature settings, even when a scope retains its v1 name.
- The response includes all components available in the API version, including disabled ones. Check `enabled` and each component’s supported `scopes`. There is no top-level response `scopes` property.
- Never log the `client_secret` or expose it to anyone except the intended user.

Evidence — [[raw/stripe-connect-using-v2-account-sessions-2026-12-29|Use the Account Sessions v2 API, December 29]] · Lines 5–17 cover access and component eligibility. Lines 21–25 explain request and response permissions. Lines 27–58 show the `2026-12-16.preview` request example. Lines 60–98 cover the abbreviated response and client secret warning. Lines 100–122 map v1 features to v2 scopes.

## Related

[[stripe]] · [[stripe-connect-embedded-components]]

## Raw Sources

- [[raw/stripe-connect-using-v2-account-sessions-2026-12-29|December 29, 2026 · Use the Account Sessions v2 API]]

