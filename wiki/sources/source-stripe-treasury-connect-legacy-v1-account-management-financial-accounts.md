---
title: "Stripe — Working with financial accounts in legacy Treasury for platforms v1"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/account-management/financial-accounts"
raw_files:
  - "stripe-treasury-connect-legacy-v1-account-management-financial-accounts-2026-11-07.md"
tags: [stripe, treasury-financial-accounts]
---

## Overview

The November 7, 2026 guide described how platforms provisioned, managed and permanently closed financial accounts for eligible connected accounts in legacy Treasury for platforms v1. Stripe warned against building new v1 integrations and directed readers to Treasury for platforms v2 (L9–L15).

## Key takeaways and detail locators

- After API access, Stripe attached a financial account to the platform and enabled provisioning for eligible connected accounts. Each financial account held a separate balance and could serve as a source or destination for money movement. The API supported moving funds from the connected account balance to the financial account balance (L13–L15).
- Stripe recommended testing in a sandbox before live creation. Test financial accounts could neither send nor receive real money, operate in live mode nor generate live accounts with real routing and account information (L17).
- Creation used `POST /v1/treasury/financial_accounts` with the connected account ID in the `Stripe-Account` header. The guide specified a limit of three financial accounts per connected account and the same limit for the platform account. Closed accounts did not count. It directed platforms to treasury-support@stripe.com for higher thresholds without promising an increase (L21–L23).
- Regardless of requested features, the connected account needed `capabilities.treasury` set to `active`. The guide used Accounts v1 to check capabilities and said Accounts v2 did not support Treasury workflows. Accounts v1 could manage `treasury` and `card_issuing` even for accounts created through Accounts v2. Requesting the `card_issuing` feature during creation without the corresponding connected account capability caused an error (L83–L101).
- The guide also allowed creation before onboarding requirements were fulfilled. In that case, the financial account opened asynchronously and `treasury.financial_account.features_status_updated` reported features still restricted by outstanding requirements. The guide did not specify when `treasury` had to become active relative to that sequence (L83, L306–L315).
- The creation example showed an open account with pending features and no ABA financial address until `financial_addresses.aba` activated. The feature arrays distinguished active, pending and restricted features, with restricted features requiring action (L129–L159, L218–L238).
- Update and retrieval used the connected account ID in `Stripe-Account`. Retrieval omitted the full account number by default. The GET example requested it through the query parameter `expand[]=financial_addresses.aba.account_number` (L162–L192).
- Permanent closure required no pending inbound transfers and cancellation of all attached Issuing cards. The account also needed either a zero balance and no activity in the preceding 75 days or a forwarding destination for incoming debits and credits. That destination could be another financial account or a verified external account. Closure did not change retention of associated objects such as transactions (L244–L252).
- The platform posted to the financial account’s `/close` endpoint with the connected account ID in `Stripe-Account`. A returned `closed` status confirmed irreversible closure (L250, L254–L271). The forwarding example supplied an external bank account through `forwarding_settings` with type `payment_method`. The guide did not show how to configure another financial account as the destination (L248, L294–L302).
- Stripe could automatically forward debits and credits when forwarding settings were supplied at closure. In rare cases Stripe could not automatically return transactions received after closure. The platform owner remained responsible for resulting negative balances. Stripe support helped return remaining funds owed to sellers or service providers and resolve negative balances (L290–L302).
- The webhook list covered creation, closure and feature status changes. Requesting new features could also trigger `account.updated` when requirements changed and fields entered `pending_verification` (L308–L315).

## Related

- [[stripe]]
- [[stripe-treasury-financial-accounts]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-account-management-financial-accounts-2026-11-07|treasury/connect/legacy/v1/account-management/financial-accounts · 2026-11-07]]
