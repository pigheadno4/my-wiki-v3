---
title: "Stripe — How Treasury for platforms works"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/how-treasury-for-platforms-works"
raw_files:
  - "stripe-treasury-connect-how-treasury-for-platforms-works-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide described how Connect platforms could use Accounts v2 configurations and financial accounts to let connected accounts hold funds, pay bills and manage cash flow. It covered onboarding, account ownership, money movement and API request context (L9–L11, L45–L89).

## Key takeaways and detail locators

- Treasury for platforms required a Connect integration. The platform could combine configuration capabilities but had to collect the information required for each before the connected account could use it. `money_manager` enabled balance management through financial accounts. The guide linked to preview API references for `merchant`, `customer`, `recipient` and `money_manager` and also described `card_creator` (L45–L53).
- To enable Treasury for platforms for an existing v1 Account, the guide allowed the platform to supply that Account’s v1 ID to a v2 endpoint (L55).
- Stripe automatically assigned the platform a financial account during onboarding. The sandbox account supported testing without affecting the live platform financial account, where the platform held its own working capital. The platform could create additional accounts to separate balances. The linked v2 `FinancialAccount` reference used the preview API version (L59–L62, L70).
- The platform could create financial accounts for a connected account only after the relevant capabilities became active. The limit was 10 financial accounts per connected account and 10 for the platform account. The guide directed requests for a higher limit to [Treasury support](mailto:treasury-support@stripe.com) (L72–L74).
- Payment and financial account balances remained separate. The platform could move funds from its financial accounts to connected accounts’ financial accounts. `Payouts` sent funds from a payments balance to financial accounts, `OutboundPayments` moved funds between financial accounts owned by different Stripe users, and `OutboundTransfers` moved funds between the same owner’s financial accounts or payments balance (L78–L83).
- A third-party payout required creating an Account with the `recipient` configuration. The guide linked to the preview API reference for that configuration (L68).
- Requests defaulted to the account associated with the API key. The platform omitted `Stripe-Context` for its own financial account and supplied the connected account’s ID in that header when acting on its behalf (L64–L67, L87–L89).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-how-treasury-for-platforms-works-2026-11-07|treasury/connect/how-treasury-for-platforms-works · 2026-11-07]]
