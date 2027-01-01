---
title: "Stripe — Account Sessions for Connect embedded components"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/account_sessions"
raw_files:
  - "stripe-api-account-sessions-2026-11-07.md"
tags: [stripe, connect, connected-accounts, account-sessions, embedded-components, api-v1]
---

## Summary

The November 7, 2026 Stripe API overview describes an AccountSession as the way a Connect platform grants access to a connected account in Connect embedded components. It lists `POST /v1/account_sessions` as the create endpoint (raw lines 9–13).

- [[source-stripe-api-account-sessions-object#September 2024 Acacia tax embedded components]] — 2024-09-30.acacia reference. Acacia Account Session Tax Settings and Tax Registrations.

## Session lifecycle

Stripe recommends creating a new AccountSession each time an embedded component needs to be displayed to the user. AccountSessions expire relatively quickly and are single-use. The overview instructs platforms to avoid saving them in a database and gives no numeric expiry (raw line 15).

## Related Pages

- [[stripe]]
- [[source-stripe-glossary#Key Payment API Terms|Client-secret terminology]]
- [Create an Account Session](https://docs.stripe.com/api/account_sessions/create.md) — request and response reference
- [Connect embedded components](https://docs.stripe.com/connect/get-started-connect-embedded-components.md) — setup guide

## Related raw API references

- [[raw/stripe-api-account-sessions-create-2026-11-07|Create an Account Session]]
- [[raw/stripe-api-account-sessions-object-2026-11-07|The Account Session object]]

## Raw Sources

- [[raw/stripe-api-account-sessions-2026-11-07|Account Sessions API overview, captured 2026-11-07]]
