---
title: "Stripe — Create a Connect Account Link"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/account_links/create"
raw_files:
  - "stripe-changelog-acacia-2024-09-30-account-link-api-default-fields-v1-2026-11-07.md"
  - "stripe-api-account-links-create-2026-11-07.md"
tags: [stripe, connect, onboarding, account-links, api-v1]
---

## Summary

Stripe's November 7, 2026 reference describes `POST /v1/account_links` creating an AccountLink object with a single-use Stripe URL for Connect Onboarding. The example uses `Stripe-Version: 2026-10-28.endive` and shows an `account_link` object with `created`, `expires_at` and `url`. The timestamps are example values (raw lines 5–29).

## Required fields and update eligibility

Supply the connected Account ID in `account`, a link `type`, `refresh_url`, and `return_url`. `account_onboarding` collects outstanding requirements. `account_update` displays populated fields and lets the user edit previously supplied information (raw lines 32–46 and 57–61).

The platform must be responsible for requirements collection to create an `account_update` link, as with Custom accounts. Accounts with access to a Stripe-hosted Dashboard are excluded from `account_update`. For accounts without that access where Stripe is liable for negative balances, the reference directs platforms to use embedded components. The optional `collection_options` object controls what Stripe collects in the onboarding flow. It replaces the deprecated `collect` parameter (raw lines 40–55).

### September 2024 Acacia Account Link collection fields

For `2024-09-30.acacia`, the changelog makes `collection_options.fields` optional when creating an Accounts v1 Account Link and defaults it to `currently_due`. An integration that specifies `future_requirements` can omit `fields` (Changelog raw lines 5–21 and 55–64).

The binding change tables mark the field optional in Java and Node.js. They list no binding change for Ruby, Python, PHP, Go or .NET. The separate Upgrade section provides package-version and testing guidance (Changelog raw lines 23–53 and 68–141). See [[source-stripe-api-v2-core-account-links-create|Accounts v2 Account Link Create]] for the separate v2 contract.

## Redirect handling

The flow redirects to `refresh_url` when the link has expired, has already been visited or is otherwise invalid. The refresh handler should try to create a new Account Link using the same parameters, redirect to the fresh URL, and show a useful error if generation or redirection fails. The separate `return_url` is used when the user leaves or completes the linked flow. Its receipt alone does not distinguish those outcomes (raw lines 57–65).

## Related Pages

- [[stripe]]
- [Connect Onboarding](https://docs.stripe.com/connect/custom/hosted-onboarding.md)
- [Create a Login Link](https://docs.stripe.com/api/accounts/login_link/create) is the separate API reference for access to the Express Dashboard.

- [[source-stripe-api-v2-core-account-links-create]] — Separate Core Accounts v2 Account Link creation contract.

## Related raw API references

- [[raw/stripe-api-account-links-2026-11-07|Account Links family]]
- [[raw/stripe-api-account-links-object-2026-11-07|The Account Link object]]
- [[raw/stripe-api-accounts-login-link-create-2026-11-07|Express Dashboard Login Link creation]]

## Raw Sources

- [[raw/stripe-changelog-acacia-2024-09-30-account-link-api-default-fields-v1-2026-11-07|Acacia Accounts v1 Account Link collection fields default, API 2024-09-30.acacia]]
- [[raw/stripe-api-account-links-create-2026-11-07|Create an Account Link API reference, captured 2026-11-07]]
