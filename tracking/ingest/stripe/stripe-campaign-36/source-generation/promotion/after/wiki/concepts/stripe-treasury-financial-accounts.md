---
title: "Stripe Treasury Financial Accounts"
type: concept
category: technology
tags: [stripe, treasury, financial-accounts, connect, api-v1]
---

## Overview

A FinancialAccount holds money separately from the Payments balance and serves as a source or destination for Treasury money movement. The [[source-stripe-api-treasury-financial-accounts|November 2026 Financial Accounts reference]] classifies the listed operations as Treasury for platforms v1 and directs new integrations to v2 Financial Accounts.

## Balances and financial addresses

- The [[source-stripe-api-treasury-financial-accounts-object#Balances and financial addresses|FinancialAccount Object]] describes positive balances as funds belonging to the user and negative balances as funds owed. The November capture limits held balances to USD. Financial addresses contain credentials that resolve to the account.

- [[source-stripe-api-v2-money-management-financial-addresses]] — Money Management v2 Financial Addresses and currency-specific limits. This operation family is separate from the legacy Treasury v1 object.

- [[source-stripe-api-v2-money-management-financial-addresses-credit]] — Simulate crediting a Financial Address through the separate Money Management v2 test helper.

## Feature activation and restrictions

- The [[source-stripe-api-treasury-financial-account-features|Financial Account Features API]] describes effective access through feature `status` and `status_details`. Stripe or the platform can control the request through `requested`.
- The [[source-stripe-api-treasury-financial-account-features-object|FinancialAccount Features Object]] distinguishes same-owner inbound and outbound transfers, outbound payments to someone else, and intra-Stripe flows between FinancialAccounts.
- [[source-stripe-api-treasury-financial-account-features-update|Update Treasury FinancialAccount Features]] documents the POST route and nested Features response. Its example sends `card_issuing[requested]=false` and omits `card_issuing` from that response.
- The [[source-stripe-api-treasury-financial-accounts-object#Account status and features|FinancialAccount Object]] documents the feature lists, the nullable `features` hash requested through `expand`, and platform restrictions.

- [[raw/stripe-api-treasury-financial-account-features-retrieve-2026-11-07]] — Financial Account Features Retrieve endpoint.

- [[source-stripe-issuing-integration-guides-embedded-finance]] — November 2026 US Issuing and legacy Treasury walkthrough for active capability, requested features, owned-bank funding and card-spend balance effects.

## Financial Account operations

- The [[source-stripe-api-treasury-financial-accounts-create|Create a Treasury FinancialAccount API]] documents a default limit of three FinancialAccounts per connected account and requires the `supported_currencies` array.
- The [[source-stripe-api-treasury-financial-accounts-update|Update a Treasury FinancialAccount API]] documents closure-related `forwarding_settings` for bringing the balance to zero, along with optional feature requests and platform restrictions.

- [[raw/stripe-api-treasury-financial-accounts-list-2026-11-07]] — Financial Accounts List endpoint.

- [[raw/stripe-api-treasury-financial-accounts-retrieve-2026-11-07]] — Financial Accounts Retrieve endpoint.

- [[source-stripe-api-treasury-financial-accounts#January 2025 Acacia multiple Treasury Financial Accounts|January 2025 Acacia multiple Treasury Financial Accounts]] — The January 2025 Acacia Treasury v1 release announced multiple FinancialAccounts for accounts with Treasury for platforms enabled and added a FinancialAccount Close operation.

## Related routes

- [[stripe-financial-account-disclosures]] — The React disclosure wrapper has separate rendering and eligibility evidence.

- [[source-stripe-api-balance-balance-object]] — Stripe processing Balance object and its own currency buckets.

- [[source-stripe-api-v2-overview]] — Separate Accounts v2 API conventions and response shaping.

- [[source-stripe-api-account-sessions#January 2025 Acacia Issuing and Treasury embedded components]] — 2025-01-27.acacia reference. Four Issuing and Treasury Account Session Create component controls.

- [[source-stripe-api-account-sessions#November 2026 Connect embedded financial account]] — Embedded financial account scope, permissions and component actions.

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded financial account rewards]] — Connect Financial Account Rewards surface, scope and permissions.

- [[source-stripe-issuing-commercial-compliance]] — November 2026 Stripe guidance for US commercial Treasury for platforms configuration, communications, disclosures, and oversight.

