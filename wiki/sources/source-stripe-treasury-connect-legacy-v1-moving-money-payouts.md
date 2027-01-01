---
title: "Stripe — Treasury for platforms v1 payouts and platform top-ups"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/payouts"
raw_files:
  - "stripe-treasury-connect-legacy-v1-moving-money-payouts-2026-11-07.md"
tags: [stripe, treasury-money-movement]
---

## Overview

The November 7, 2026 guide described legacy Treasury for platforms v1 payouts from payments balances to financial accounts and top-ups from a platform’s financial account back to its payments balance. Stripe warned against building new v1 integrations because v1 lacked many features introduced in Treasury for platforms v2 (L9–L13, L172–L176).

## Key takeaways and detail locators

- Both flows required registering the financial account as an external `BankAccount`. For connected account payouts, the guide used the account’s external accounts API with the financial account’s routing and account numbers. For platform payouts and top-ups, it directed platforms to the Dashboard (L17–L20).
- With no existing USD default, the financial account became the connected account’s default payout destination. Setting `default_for_currency=true` could replace an existing default and redirect scheduled automatic payouts (L22–L32, L80–L82).
- Fifth Third access was limited to preview users. For connected account payouts, the guide offered setup by financial account ID and required requesting `intra_stripe_flows` on the financial account (L54–L70).
- Automatic payouts made incoming card funds available by default two business days after receipt (T+2). ACH and other payment types took longer. Following platform-level credit approval, faster payouts could be enabled separately for each connected account. The T+1 schedule covered all payment types, including ACH, with `interval=daily` and `delay_days=1`. Platforms could request manual or automatic faster payout access, or both, through Treasury support (L84–L105).
- Manual payouts could move part of an account’s balance through `POST /v1/payouts` with the associated bank account ID as `destination`. The `standard` method drew only on `available` funds, with arrival generally within two hours. Platforms enabled for faster payouts could request `instant` payouts to connected accounts’ financial accounts within 30 minutes, including on weekends and holidays, drawing on `instant_available` funds (L123–L138, L154–L162).
- Sandbox API keys could simulate payouts to connected accounts’ financial accounts. Simulating payouts to the platform’s financial account required the sandbox Dashboard’s **Add money** action under **Balances** (L164–L168).
- A Connect platform owner could top up the platform balance from its own financial account with `financial_addresses.aba` active. The platform had to make that financial account its default external bank account in the Dashboard before calling `POST /v1/topups`. New `BankAccount` objects were automatically verified without microdeposits when the same business owned the financial account and the `BankAccount` object (L170–L176).

> [!warning] Contradiction
> In the November 7, 2026 captures, the legacy v1 payouts guide says standard manual payouts generally arrive within two hours and instant manual payouts within 30 minutes for platforms with faster payouts enabled. The [[source-stripe-treasury-connect-legacy-v1-money-movement-timelines|legacy v1 timing guide]] and the [[source-stripe-treasury-connect-money-movement-timelines|current timing guide]] give one business day for standard and within an hour for eligible instant payouts. The standard estimates disagree. The instant windows overlap. These guides do not establish a single delivery time.

## Related

- [[stripe]]
- [[stripe-treasury-money-movement]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-moving-money-payouts-2026-11-07|treasury/connect/legacy/v1/moving-money/payouts · 2026-11-07]]
