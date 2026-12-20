---
title: "Stripe Issuing — Funding strategies for stablecoin-backed cards"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/stablecoin-cards/funding-strategies"
raw_files:
  - "stripe-issuing-stablecoin-cards-funding-strategies-2026-11-07.md"
tags: [stripe, issuing, stablecoins, funding, bridge, financial-accounts]
---

## Custody, access and reconciliation

The November 7, 2026 [[stripe|Stripe]] guide compares three [[stripe-issuing#Funding|Issuing funding strategies]]. The choice determines custody, balance tracking, authorization-time movement and returned funds. [November guide, lines 7–26](../../raw/stripe-issuing-stablecoin-cards-funding-strategies-2026-11-07.md#L7-L26)

| Path | Control, verification and balance | Card linkage and movement |
| --- | --- | --- |
| Bridge custodial wallet | Bridge has custody and verifies the customer. The integrator controls and tracks funds through Bridge APIs. Supports consumer and commercial programs. | `crypto_wallet[type]=bridge_wallet`. Bridge pulls at authorization without prior onchain approval. Refunds and excess funds go to the Bridge wallet. |
| Non-custodial wallet | The user or the integrator on their behalf controls the wallet. Bridge verifies the customer. Track balances onchain because Bridge does not track them. Supports consumer and commercial programs. | `crypto_wallet[type]=standard`. Grant onchain approval before the first purchase. Bridge pulls at authorization and returns refunds and excess to the linked wallet. Prebuilt Privy components are for Privy wallets on this branch, and the integration link scopes the prebuilt components to consumer cards. |
| Stripe financial account | Commercial private preview. Stripe holds funds for the connected account and verifies through Connect. Use Stripe APIs, including Financial Accounts v2 for balance tracking. | `financial_account_v2`. The card draws from the financial-account balance without wallet approval. Refunds and excess return to that connected account’s financial account. |

Use the [[source-stripe-issuing-bridge-stablecoin-cards#Card and wallet funding|Bridge implementation]] and [[source-stripe-issuing-bridge-stablecoin-cards-noncustodial-wallets|non-custodial approvals]] for those mechanics. The selector’s non-custodial purchase wording is a high-level description. The separate [[source-stripe-issuing-bridge-stablecoin-cards-hold-details|authorization holds guide]] includes reserves and program fees when applicable. The [[source-stripe-issuing-stablecoin-cards-for-financial-accounts|financial-account integration]] and [[source-stripe-issuing-how-issuing-works#Card funding architectures|general Issuing architectures]] are separately scoped. [November guide, lines 28–36 and 49–57](../../raw/stripe-issuing-stablecoin-cards-funding-strategies-2026-11-07.md#L28-L57)

## Wallet sharing and availability

A consumer wallet belongs to only one cardholder. Commercial cards and cardholders may share a wallet when they belong to the same business and its connected account. For a wallet in another provider’s custody, the guide directs platforms to ask Stripe whether the card contracts support it, or to use a separate card-spend wallet funded by the existing wallet. Supported assets and chains depend on funding strategy. Use the [asset and chain reference](https://docs.stripe.com/stablecoins/availability.md#issuing) and confirm the intended stablecoin with Stripe. [November guide, lines 36–47](../../raw/stripe-issuing-stablecoin-cards-funding-strategies-2026-11-07.md#L36-L47)

## Raw Sources

- [[raw/stripe-issuing-stablecoin-cards-funding-strategies-2026-11-07|November 7, 2026 stablecoin-backed card funding strategies]]
