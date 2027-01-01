---
title: "Stripe — Use v2 APIs with Financial Accounts v1"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-treasury-for-platforms]
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/using-v2-with-v1"
raw_files:
  - "stripe-treasury-connect-legacy-v1-using-v2-with-v1-2026-12-29.md"
---

## December 29, 2026 · Use v2 APIs with Financial Accounts v1

The December 29, 2026 guide explains how existing Treasury for platforms integrations can retain Financial Accounts v1 onboarding and use selected Money Management v2 APIs under `2026-12-16.preview`. Stripe advises against building a new v1 integration.

- Platforms can use v2 OutboundPayments in more than 100 destination currencies, apply the `recipient` configuration to recipient Accounts v2 and create their PayoutMethods. Routing international payments through v2 while retaining domestic payouts on v1 is optional.
- Stripe automatically projects existing connected accounts and Treasury accounts. Platforms that continue onboarding or provisioning accounts must accommodate asynchronous projection. A new v1 Financial Account requires the connected account’s v1 `treasury` capability to be active before projection begins. Wait for `v2.money_management.financial_account.updated` to confirm projection before requesting further money manager capabilities.
- During projection, Stripe applies `money_manager` to the owner’s v2 Account and requests `business_storage.inbound.usd` and `business_storage.outbound.usd`. Both inherit limitations if `treasury` is unrequested or restricted. The projected v1 Financial Account ID accesses the same balance in v2. Reservations and spending by v2 OutboundPayments appear immediately in v1 balance reads.
- For v2 OutboundPayments, request the appropriate v2 bank account or paper check capability. Paper checks require separate Stripe access. Manage the v1 `outbound_payments` feature independently if using v1 OutboundPayments. To disable all money movement, unrequest every variant in both versions. Closing a v1 Financial Account prevents new v2 OutboundPayments using its ID.
- USD financial addresses require separate Stripe enablement. The additional bank details receive funds into the same Financial Account and preserve existing v1 ABA routing and account details.
- In v1 Transactions, a `flow_type` beginning with `money_management_` identifies a v2 flow. Retrieve each OutboundPayment through its own API version. To track new transaction writes, listen for `v2.money_management.transaction.created` and retrieve the full v2 Event for `data.treasury_transaction`, the ID usable in v1. Ordinary listing and exporting can continue without this webhook.
- Testing requires a sandbox for the platform and connected account. Test mode keys on live accounts and test connected accounts created with those keys are unsupported. This restriction does not apply to live mode.

Evidence — [[raw/stripe-treasury-connect-legacy-v1-using-v2-with-v1-2026-12-29|Use v2 APIs with Financial Accounts v1, December 29]] · December 29, 2026, lines 7–24 cover legacy platform scope and preview features, 26–42 cover shared balances and USD financial addresses, 44–94 cover transaction lookup, 96–110 cover account roles and existing objects, 112–126 cover Financial Account projection, 128–161 cover transaction events and ID mapping, 163–169 cover Account projection, 171–213 cover independent capability controls and closure, and 215–219 cover sandbox and live mode.

## Related

[[stripe]] · [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-using-v2-with-v1-2026-12-29|December 29, 2026 · Use v2 APIs with Financial Accounts v1]]

