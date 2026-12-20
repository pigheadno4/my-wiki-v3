---
title: "Stripe — Connect Accounts v1 API overview"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/accounts"
raw_files:
  - "stripe-api-accounts-2026-11-07.md"
tags: [stripe, connect, connected-accounts, accounts-v1, accounts-v2, onboarding]
---

## Summary

The November 7, 2026 Accounts overview lists the v1 Connect Account operations and describes the Account as a Stripe account representation. Retrieving it can show current requirements and whether the account can make live charges or receive payouts. Stripe recommends Accounts v2 for new integrations representing a user in place of `/v1/accounts` and `/v1/customers`. The capture still lists the v1 endpoints (raw lines 7–44).

## Accounts v1 operations and events

| Operation | Method and path |
| --- | --- |
| Create | `POST /v1/accounts` |
| Update | `POST /v1/accounts/{id}` |
| Retrieve | `GET /v1/accounts/{id}` |
| List connected accounts | `GET /v1/accounts` |
| Delete | `DELETE /v1/accounts/{id}` |
| Reject | `POST /v1/accounts/{id}/reject` |
| Unreject | `POST /v1/accounts/{id}/unreject` |

The overview says `account.updated` occurs when the account's status or a property changes (raw lines 7–40). Endpoint-specific conditions and response schemas are in the related references below.

## Field visibility during onboarding

When `controller.requirement_collection=application`, as with Custom accounts, the overview says the referenced Account properties are always returned. For `controller.requirement_collection=stripe`, which includes Standard and Express accounts, some properties are returned only until the platform creates an Account Link or Account Session to start Connect Onboarding. Use the object reference to check particular fields (raw lines 44–48).

- [[source-stripe-api-persons-object]] — Person object field reference, including selected identity fields and the separate verification status.

- [[source-stripe-api-persons-retrieve]] — Connected Account Person retrieval by Account and Person IDs.

- [[source-stripe-api-persons]] — Persons API family and its separate onboarding-related read and update limits.

- [[source-stripe-api-persons-update]] — Amend a Person relationship and review its separate onboarding field scope.

- [[source-stripe-api-accounts-object#March 2025 Basil read-only KYC fields]] — 2025-03-31.basil reference. Listed Account and Person read-only KYC fields across requirement collection modes.

## Related Pages

- [[stripe]]
- [[source-stripe-accounts-v2-use-accounts-as-customers]] — customer-configured Account integration guide
- [[source-stripe-api-account-links-create]] and [[source-stripe-api-account-sessions]] — onboarding routes
- [[source-stripe-api-account-reject]] and [[source-stripe-api-account-unreject]] — endpoint-specific rejection and reversal rules

- [[source-stripe-api-capabilities]] — Capabilities API family and capability event scope.

- [[source-stripe-api-authentication#Connected-account request context]] — Connected-account request context.

- [[source-stripe-api-v2-core-accounts]] — Separate Accounts v2 family and its configuration model.

## Related raw API references

- [[raw/stripe-api-accounts-object-2026-11-07|Accounts v1 object schema]]
- [[raw/stripe-api-accounts-create-2026-11-07|Create an account]]
- [[raw/stripe-api-accounts-update-2026-11-07|Update an account]]
- [[raw/stripe-api-accounts-retrieve-2026-11-07|Retrieve an account]]
- [[raw/stripe-api-accounts-list-2026-11-07|List connected accounts]]
- [[raw/stripe-api-accounts-delete-2026-11-07|Delete an account]]
- [[raw/stripe-api-v2-core-accounts-2026-11-07|Accounts v2 API family]]

## Raw Sources

- [[raw/stripe-api-accounts-2026-11-07|Accounts v1 overview, captured 2026-11-07]]
