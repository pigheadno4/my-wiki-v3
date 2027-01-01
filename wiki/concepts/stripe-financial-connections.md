---
title: "Stripe Financial Connections"
type: concept
category: technology
tags: [stripe, stripe-financial-connections]
---

## Overview

Stripe Financial Connections lets users securely share financial account data with a business for bank account verification, Connect payouts and data products. See [[source-stripe-financial-connections#December 29, 2026 · Stripe Financial Connections|Stripe Financial Connections]].

Stripe Financial Connections lets customers reauthorize previously linked financial accounts to restore data access, refresh tokenized account numbers, change data permissions or extend an active connection. See [[source-stripe-financial-connections-relink#December 29, 2026 · Relink a Financial Connections account with your user's permission|Relink a Financial Connections account with your user's permission]].

## December 2026 documentation

- [[source-stripe-api-financial-connections-accounts-object#December 29, 2026 · Manage bank accounts with Tokenized Account Numbers|Manage bank accounts with Tokenized Account Numbers]] — Stripe Financial Connections guide to TAN availability and when to create a new ACH Direct Debit `PaymentMethod` or payout External Bank Account after TAN expiry or deactivation.

- [[source-stripe-financial-connections#December 29, 2026 · Stripe Financial Connections|Stripe Financial Connections]] — Stripe Financial Connections overview for checking business and bank account geography before collecting accounts for ACH or Canadian PAD payments.
- [[source-stripe-financial-connections-fundamentals#December 29, 2026 · Financial Connections fundamentals|Financial Connections fundamentals]] — Stripe Financial Connections fundamentals guide covering empty Session results and `automatic` verification for payment integrations when bank linking fails.
- [[source-stripe-financial-connections-inactive-accounts#December 29, 2026 · Manage inactive Financial Connections accounts|Manage inactive Financial Connections accounts]] — Stripe Financial Connections guide to filtering accounts by estimated deactivation date and prompting customers to relink when `status_details.inactive.action` is `relink_required`.
- [[source-stripe-financial-connections-ownership-match#December 29, 2026 · Verify bank account ownership with Financial Connections|Verify bank account ownership with Financial Connections]] — Stripe Financial Connections Ownership Match preview guide for requesting server-side match scores after collecting an Account with `ownership` permission.
- [[source-stripe-financial-connections-relink#December 29, 2026 · Relink a Financial Connections account with your user's permission|Relink a Financial Connections account with your user's permission]] — Stripe Financial Connections relink guide for choosing a hosted or embedded flow and restoring payment method use after TAN expiry.
- [[source-stripe-financial-connections-relink-api-payments-or-payouts#December 29, 2026 · Relink Financial Connections accounts used for payments or payouts.|Relink Financial Connections accounts used for payments or payouts.]] — Stripe Financial Connections API guide for relinking one eligible bank account for payments or payouts and deciding when to create new payment methods.
- [[source-stripe-financial-connections-relink-hosted#December 29, 2026 · Hosted relink|Hosted relink]] — In the Dashboard hosted relink public preview, select eligible Financial Connections accounts and confirm **Request relink** so Stripe emails the customer associated with each selected account a repair link. API session creation is in private preview.

- [[source-stripe-api-financial-connections-sessions-object#December 29, 2026 · The Session object|The Session object]] — Financial Connections Session object reference for interpreting collected accounts, requested permissions, the country filter example and `livemode` in sandbox environments.
