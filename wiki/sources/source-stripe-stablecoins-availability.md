---
title: "Stripe — Supported stablecoin and crypto assets and networks"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stablecoins/availability"
raw_files:
  - "stripe-stablecoins-availability-2026-11-07.md"
tags: [stripe, stablecoins]
---

## Overview

The November 7, 2026 availability matrix documented asset and blockchain combinations for storage, payouts, issuing, payments and Crypto Onramp. It distinguished merchant regions from payout destinations and consumer locations where applicable.

## Key takeaways and detail locators

- **Storage** listed OUSD and USDC on Tempo, Base, Solana and Ethereum in the US and more than 100 other countries. The linked country list was outside this capture. (L9–22)
- **Payouts** listed US and EU merchants with global payout destinations for both OUSD and USDC. Both used Tempo, Base, Solana and Ethereum. USDC also listed Arbitrum, Avalanche, Optimism, Polygon and Stellar. The guide directed users to Bridge for custom flows when Stripe Stablecoin Payouts did not support a region, corridor, asset or network. (L24–46)
- **Issuing** listed OUSD and USDC on Tempo, Base, Ethereum and Solana, with World Chain and Linea also listed for USDC. Both rows covered more than 60 countries across the US, Latin America, the Caribbean, Africa and Asia. Stripe also described card issuing backed by any custom Bridge-issued stablecoin and possible support for additional EVM chains and assets on request through a Stripe representative. (L48–65)
- **Payments** listed OUSD and USDC on Tempo, Base, Solana and Ethereum for merchants in the US, EU, Hong Kong, Mexico and Switzerland. USDG on Ethereum was listed only for US merchants. All three rows described global consumer coverage excluding sanctioned countries. (L67–89)

> [!warning] Contradiction
> The November direct stablecoin payments guide listed USDP as an asset and included Polygon among the networks for USDC. This availability matrix listed OUSD, omitted USDP and did not list Polygon for USDC. The direct guide’s private-preview qualifications still apply to its account of checkout. The difference does not establish removal or general access. (L67–89)

- **Crypto Onramp** listed all Stripe-supported merchant countries for every asset. For US and EU consumers, it listed OUSD on Tempo, Base, Solana and Ethereum, BTC on Bitcoin, SOL on Solana and POL on Polygon. AVAX on Avalanche was US-only. XLM on Stellar covered the US and EU, excluding New York. (L91–99, L110–120)
- **Onramp network exceptions** narrowed USDC from Ethereum, Solana, Polygon, Avalanche, Base and Stellar in the US to Ethereum and Stellar in the EU. ETH was listed on Ethereum and Base in the US, with only Ethereum supported in the EU. (L100–109, L120)

## Related

- [[stripe]]
- [[stripe-stablecoins]]

## Raw Sources

- [[raw/stripe-stablecoins-availability-2026-11-07|stablecoins/availability · 2026-11-07]]
