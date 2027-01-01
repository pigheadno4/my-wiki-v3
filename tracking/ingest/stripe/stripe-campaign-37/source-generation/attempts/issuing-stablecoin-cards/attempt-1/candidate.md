---
title: "Stripe Issuing — Stablecoin-backed card funding and availability"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/stablecoin-cards"
raw_files:
  - "stripe-issuing-stablecoin-cards-2026-11-07.md"
tags: [stripe, issuing, stablecoins, bridge, financial-accounts]
---

## Program scope

The November 7, 2026 [[stripe|Stripe]] overview describes prepaid or debit cards that spend stablecoin balances. It covers consumer cards for individuals and commercial cards for businesses and their employees. On the Bridge route, Stripe provides card issuance and processing, Bridge verifies cardholders and moves wallet funds onchain, and cardholders can use businesses worldwide that accept their card’s Visa or Mastercard network. Program approval and cardholder location still govern where a platform can issue. The overview also names physical cards, wallets, spending controls and disputes among supported Issuing features. [November guide, lines 5–23 and 29–34](../../raw/stripe-issuing-stablecoin-cards-2026-11-07.md#L5-L34)

## Funding and preview availability

| Funding path | Scope in the guide |
| --- | --- |
| Custodial Bridge wallet | Bridge holds the wallet, the integrator manages it through the Bridge API, and the path is in public preview. |
| Supported non-custodial wallet | Users or the integrator control the wallet, including the optional Privy route. Bridge pulls at authorization. This path is in public preview. |
| Stripe financial account | A stablecoin balance backs the card. This path is in private preview with separate eligibility. The overview routes this option to a Connect integration. |

The guide directs platforms to Stripe Sales for access. See [[source-stripe-issuing-bridge-stablecoin-cards#Card and wallet funding|Bridge integration and wallet funding]] and the distinct [[source-stripe-issuing-stablecoin-cards-for-financial-accounts|financial-account card integration]]. The [[source-stripe-issuing-customize-your-program#Networks and US funding types|US program matrix]] has its own private-preview label and network/product context. [November guide, lines 9 and 15–27](../../raw/stripe-issuing-stablecoin-cards-2026-11-07.md#L9-L27) · [Integration links, lines 46–50](../../raw/stripe-issuing-stablecoin-cards-2026-11-07.md#L46-L50)

## Market approval and launch

Stripe describes issuance in more than 60 cardholder countries across the US, Latin America, the Caribbean, Africa and Asia. Onboarding determines the specific markets approved for a program. The overview says consumer-program platforms can be based in most non-sanctioned countries and commercial-program platforms in countries where Stripe offers payments. See [[source-stripe-issuing-global#Stablecoin-backed cards in public preview|global Issuing context]] and [supported stablecoins and chains](https://docs.stripe.com/stablecoins/availability.md#issuing) for the separate asset and network reference. [November guide, lines 25–36](../../raw/stripe-issuing-stablecoin-cards-2026-11-07.md#L25-L36)

Start with [[source-stripe-issuing-stablecoin-cards-onboarding|program onboarding and launch requirements]], choose a [[source-stripe-issuing-stablecoin-cards-funding-strategies|funding strategy]], then follow its integration guide. The overview separately links optional [Privy prebuilt components](https://docs.privy.io/financial-flows/cards/pre-built-components/overview) for consumer cards. See [[stripe-issuing#Funding|Issuing funding]] for related program paths. [November guide, lines 38–50](../../raw/stripe-issuing-stablecoin-cards-2026-11-07.md#L38-L50)

## Raw Sources

- [[raw/stripe-issuing-stablecoin-cards-2026-11-07|November 7, 2026 stablecoin-backed card overview]]
