---
title: "Stripe — The Connect Account Session object"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/account_sessions/object"
raw_files:
  - "stripe-api-account-sessions-object-2026-11-07.md"
tags: [stripe, connect, account-sessions, embedded-components, client-secret, api-v1]
---

## Summary

The November 7, 2026 Stripe object reference describes the `account_session` object for Connect embedded components. Its `account` field identifies the connected account the session was created for. The response's `expires_at` is the session expiration timestamp. `livemode` is true in live mode and false in test mode (raw lines 131–153).

## Client secret and component permissions

The `client_secret` lets the platform's frontend establish secure access to the associated account. Stripe instructs platforms to avoid storing or logging it, expose it only to the connected account, and enable TLS on any page that includes it (raw lines 139–144).

The `components` object identifies which embedded components and features are enabled for that AccountSession. Components with no features have an empty `features` object. The test-mode sample shows separate `enabled` and `features` values per component. In one example, `payment_details.enabled` is false while several feature entries are true. Interpret feature settings with the component's own enablement flag. Use the response example to understand the structure and consult the create reference for request fields (raw lines 9–129 and 146–147).

## Related Pages

- [[stripe]]
- [[source-stripe-api-account-sessions]] — lifecycle and single-use guidance
- [[source-stripe-glossary#Key Payment API Terms|Client-secret terminology]]
- [Connect embedded components](https://docs.stripe.com/connect/get-started-connect-embedded-components.md) — setup and client-secret handling

## Related raw API references

- [[raw/stripe-api-account-sessions-create-2026-11-07|Create an Account Session request schema]]

## Raw Sources

- [[raw/stripe-api-account-sessions-object-2026-11-07|Account Session object reference, captured 2026-11-07]]
