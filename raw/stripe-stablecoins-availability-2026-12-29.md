<!-- Source URL: https://docs.stripe.com/stablecoins/availability -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Supported assets and networks

Use this page to determine which stablecoin assets, crypto assets, and blockchain networks Stripe supports for each product. Select a product to view its supported asset and network combinations, along with any applicable regional availability.

#### Storage

| Asset | Network | Regional availability |
| --- | --- | --- |
| OUSD | - Tempo - Base - Solana - Ethereum | - US - [+100 other countries](https://docs.stripe.com/treasury/stablecoins.md#availability-other-countries) |
| USDC | - Tempo - Base - Solana - Ethereum | - US - [+100 other countries](https://docs.stripe.com/treasury/stablecoins.md#availability-other-countries) |

#### Payouts

| Asset | Network | Merchant region availability | Payouts to… |
| --- | --- | --- | --- |
| OUSD | - Tempo - Base - Solana - Ethereum | - US - EU | Global |
| USDC | - Tempo - Base - Solana - Ethereum - Arbitrum - Avalanche - Optimism - Polygon - Stellar | - US - EU | Global |

> #### Additional assets supported by Bridge
> 
> If Stripe Stablecoin Payouts doesn’t support your region, corridor, asset, or network, use Bridge to [build custom stablecoin money-movement flows](https://apidocs.bridge.xyz/get-started/introduction/what-we-support/payment-routes#supported-blockchains-and-fiat-rails).

#### Issuing

| Asset | Network | Regional availability |
| --- | --- | --- |
| OUSD | - Tempo - Base - Ethereum - Solana | More than 60 countries across the US, Latin America, Caribbean, Africa, and Asia |
| USDC | - Tempo - Base - Ethereum - Solana - World Chain - Linea | More than 60 countries across the US, Latin America, Caribbean, Africa, and Asia |

> #### Additional assets and chains
> 
> In addition to these assets, Stripe supports stablecoin-backed card issuing on any [custom Bridge-issued stablecoin](https://apidocs.bridge.xyz/platform/issuance/overview). Stripe can also support additional EVM chains and assets on request. Contact your Stripe representative.

#### Payments

| Asset | Network | Merchant region availability | Consumers can pay from… |
| --- | --- | --- | --- |
| OUSD | - Tempo - Base - Solana - Ethereum | - US - EU - HK - MX - CH | Global1 |
| USDC | - Tempo - Base - Solana - Ethereum | - US - EU - HK - MX - CH | Global1 |
| USDG | Ethereum | US | Global1 |

1 Excludes [sanctioned countries](https://stripe.com/legal/restricted-businesses)

#### Crypto Onramp

| Asset | Network | Merchant region availability | Consumers can onramp from… |
| --- | --- | --- | --- |
| OUSD | - Tempo - Base - Solana - Ethereum | - All Stripe merchant supported countries | - US - EU |
| USDC | - Ethereum - Solana - Polygon - Avalanche - Base - Stellar | - All Stripe merchant supported countries | - US - EU1 |
| ETH | - Ethereum - Base | - All Stripe merchant supported countries | - US - EU2 |
| BTC | Bitcoin | - All Stripe merchant supported countries | - US - EU |
| SOL | Solana | - All Stripe merchant supported countries | - US - EU |
| POL | Polygon | - All Stripe merchant supported countries | - US - EU |
| AVAX | Avalanche | - All Stripe merchant supported countries | US |
| XLM | Stellar | - All Stripe merchant supported countries | - US3 - EU |

1 No EU support for Avalanche, Base, Polygon, or Solana. 2 No EU support for Base. 3 Not available in NY.
