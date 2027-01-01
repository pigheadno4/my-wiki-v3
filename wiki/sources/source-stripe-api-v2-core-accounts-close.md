---
title: "November 2026 Close an Accounts v2 Account API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/accounts/close"
raw_files:
  - "stripe-api-v2-core-accounts-close-2026-11-07.md"
tags: [stripe, accounts-v2, connect, account-closure, api-reference]
---

## Close and retain limited history

`POST /v2/core/accounts/{id}/close` removes access to the Account and its associated resources. A closed Account can no longer be operated on, but limited information remains retrievable through the API for history. The reference documents an Account object return. The Endive fixture passes `merchant`, returns Dashboard `none`, and omits `closed`. Those example fields do not establish a uniform post-close representation. (Raw lines 5–38 and 54–56.)

The parameter table marks `applied_configurations` optional and says all configurations on the Account must be passed for the request to succeed. It lists `customer`, `merchant`, and `recipient`. The reference supplies a distinct configuration-mismatch error and leaves omission behavior unresolved. (Raw lines 40–52 and 66.)

- [[raw/stripe-changelog-clover-2025-10-29-return-closed-v2-accounts-2026-11-07]] — 2025-10-29.preview reference. Dated Accounts v2 close and list behavior for closed accounts.

## Eligibility and errors

Cash balance blocks closure for a Customer configuration, or a Merchant or Recipient configuration with the transfers feature. Other recorded blockers include pending resources and Stripe-owned loss liability with a Dashboard. The error table also lists access and compatibility errors, including when the caller needs a newer API version or Connect onboarding, separate v1 Account and Customer ID rejection, 404 `not_found` and an update-worded 429 concurrency error. (Raw lines 58–74.)

- [[source-stripe-api-v2-core-accounts-create#June 2026 preview Express Accounts v2 pricing and loss responsibility]] — June 2026 preview described closure for these Express configuration pairs. The separately dated November Close reference documents a Stripe-loss Dashboard blocker.

- [[source-stripe-connect-express-dashboard#November 2026 Express Dashboard]] — Dated Express Dashboard scope and connected account tools.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Accounts and configurations|Accounts v2 account operations]]
- [[source-stripe-api-v2-core-accounts-object|Accounts v2 Account Object]]
- [[source-stripe-api-v2-core-accounts-retrieve|Retrieve an Accounts v2 Account]]
- [[source-stripe-api-accounts-delete|Connect Accounts v1 deletion]]
- [[source-stripe-accounts-v2-use-accounts-as-customers|Represent Customers with Accounts v2]]

## Raw Sources

- [[raw/stripe-api-v2-core-accounts-close-2026-11-07|November 2026 Accounts v2 Close Account reference]]
