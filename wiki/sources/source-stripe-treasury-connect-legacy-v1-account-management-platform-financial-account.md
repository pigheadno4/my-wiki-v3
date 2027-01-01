---
title: "Stripe — Platform financial accounts in legacy Treasury for platforms v1"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/account-management/platform-financial-account"
raw_files:
  - "stripe-treasury-connect-legacy-v1-account-management-platform-financial-account-2026-11-07.md"
tags: [stripe, treasury-financial-accounts]
---

## Overview

The November 7, 2026 guide described how Stripe provisioned platform financial accounts in legacy Treasury for platforms v1, how platforms managed their own accounts and how they could move funds to and from connected accounts’ financial accounts. Stripe warned against building new v1 integrations because v1 lacked many features introduced in Treasury for platforms v2 (L9–L17, L179–L191).

## Key takeaways and detail locators

- After a platform gained API access, Stripe automatically provisioned a financial account. The sandbox account supported testing without affecting the live account. The live account held the platform’s own working capital, had its own routing and account numbers and supported most of the same money movements as connected accounts’ financial accounts (L13–L17).
- Platform requests in both environments omitted the `Stripe-Account` header. Including it identified the associated connected account. The guide allowed up to three financial accounts on the platform account and documented `POST /v1/treasury/financial_accounts` for creation (L21, L179–L181).
- The Dashboard showed account details under **Balances** → **Financial accounts**. The API supported listing accounts with `GET /v1/treasury/financial_accounts`, retrieving an account by ID and retrieving its features through the account’s `/features` endpoint. The commented example said returning the full account number required expansion (L34–L65, L85–L96, L120–L129).
- Stripe used one default financial account to service the platform, including remediating connected accounts’ negative balances. The guide identified the first account created on the platform as the initial default and advised checking `is_default` for `true`. It did not explain whether the platform could change the default (L183–L187).
- The guide prohibited attaching Issuing cards to platform financial accounts but allowed attachment to connected accounts’ financial accounts (L25–L26).
- A platform could transfer funds directly from its financial account to a connected account’s financial account, but not directly to the connected account’s account balance. The guide described instant movement between financial accounts using `OutboundPayments` over the `stripe` network only for connected accounts associated with the same platform (L27–L28, L189–L191).
- Platforms had to use the Dashboard to configure their financial account as a `BankAccount` for payouts from or top-ups to the platform payments balance. They could not accelerate payouts from the platform account balance to the platform financial account (L30–L32).

> [!warning] Contradiction
> The platform features example showed `card_issuing` as active despite the explicit card attachment prohibition (L25–L26, L134–L138). The account example showed an open account with a `closed` object containing an empty reasons array, although its comments said `closed` should be null for an open account (L101–L113). The guide did not resolve either discrepancy.

## Related

- [[stripe]]
- [[stripe-treasury-financial-accounts]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-account-management-platform-financial-account-2026-11-07|treasury/connect/legacy/v1/account-management/platform-financial-account · 2026-11-07]]
