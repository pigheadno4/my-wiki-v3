---
title: "Stripe — Apps permissions reference"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/reference/permissions"
raw_files:
  - "stripe-stripe-apps-reference-permissions-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 Stripe Apps reference documented how developers requested permissions through the app manifest or CLI, how installing users accepted them, and which permissions applied to API objects, expanded responses and event subscriptions.

## Key takeaways and detail locators

- Developers listed permissions in the `permissions` array of `stripe-app.json`. The CLI command `stripe apps grant permission` took a permission name and an explanation shown during installation. Developers repeated it for each permission and could remove one with `stripe apps revoke permission`. Installing users had to accept the listed permissions before using the app. An unauthorized action could raise an invalid request error. (L17–61)
- Apps had to request at least one corresponding permission for every API object they read or wrote and for each object they expanded in a response. The resource table listed permission names and operations by product. Prices used `plan_read` and `plan_write`, for example. (L64–77, L69–154)
- `balance_transaction_source_read` allowed expansion of the Balance Transaction `source` attribute and implied read access to Application Fees, Balance, Financing Transactions, Payouts, Transfers and Balance Transfers. (L97)
- The reference listed `confirmation_token_client_read` and `confirmation_token_client_write` for client-side confirmation tokens and `confirmation_token_read` for server-side retrieval. It scoped `issuing_read` and `issuing_write` to the Issuing Dashboard interface. (L99–100, L127)
- `event_read` allowed listing and retrieving all event types. Subscribing required at least one corresponding permission for each event. The captured Event permissions section supplied no event-by-event mapping. (L103, L155–162)
- Stripe marked webhook endpoint and event destination access as sensitive because it allowed account-wide event subscriptions. `webhook_read` allowed listing endpoints and `webhook_write` allowed creating and managing destinations. (L154)
- The reference described Accounts v2 as generally available to Connect users and in public preview for other Stripe users. It directed preview participants to enable **Reusable payment methods for Global Payouts** under Account previews and features in the Dashboard and specify a preview version in code. Stripe recommended customer-configured Account objects for most use cases. (L9–15)

> [!warning] Contradiction
> Account Links and Secrets listed only `account_link_write` and `secret_write`, respectively, while describing read access too. Accounts, Object Definitions, Money Management Payout Intents, Recipient Verifications and Financial Reports listed only read permissions while describing write operations. The reference did not resolve which permissions authorized those additional operations. (L86, L94, L120, L135–136, L143–144)

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-reference-permissions-2026-11-07|stripe-apps/reference/permissions · 2026-11-07]]
