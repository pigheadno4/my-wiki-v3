---
title: "Stripe Issuing — Test stablecoin-backed cards"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/stablecoin-cards/testing"
raw_files:
  - "stripe-issuing-stablecoin-cards-testing-2026-11-07.md"
tags: [stripe, issuing, stablecoins, bridge, sandbox, testnets]
---

## Connect the test environments

The November 7, 2026 [[stripe|Stripe]] [[stripe-issuing#Testing and shipping|Issuing]] guide pairs one Stripe sandbox for cards and transactions with one Bridge sandbox for customers, verification and wallets. Each Bridge user account has its own sandbox, and the Stripe sandbox can be shared with the team. Enable Connect for commercial testing, install the Bridge Cards app in the Stripe sandbox, and use a Bridge sandbox API key with `POST /v0/cards/enable` and the Stripe sandbox account ID and `consumer` or `commercial` program type. The published example also supplies an idempotency key. The [[source-stripe-issuing-stablecoin-cards-for-financial-accounts#Issue cards and monitor changes|financial-account path]] requires only a Stripe sandbox and has separate setup. [November guide, lines 7–30](../../raw/stripe-issuing-stablecoin-cards-testing-2026-11-07.md#L7-L30)

## Prepare the customer, card and wallet

Request the `cards` endorsement for the Bridge sandbox customer. For commercial programs, create the Cardholder in the connected account Bridge created. The guide permits the test-only sponsor acceptance IP example with any valid date. Create the Card with `crypto_wallet` linked to a Bridge wallet or a non-custodial testnet wallet. Simulate a deposit for a Bridge wallet. For a non-custodial wallet, acquire tokens on the chosen testnet and submit the ERC-20 approval or Solana delegation. See [[source-stripe-issuing-bridge-stablecoin-cards#Card and wallet funding|wallet setup]] and [[source-stripe-issuing-bridge-stablecoin-cards-noncustodial-wallets#Chain-specific approvals|chain-specific approvals]]. [November guide, lines 32–45](../../raw/stripe-issuing-stablecoin-cards-testing-2026-11-07.md#L32-L45)

| Test network | Token and exact target locator |
| --- | --- |
| Tempo testnet, recommended in the guide | PathUSD. [Card and spender contracts, lines 49–55](../../raw/stripe-issuing-stablecoin-cards-testing-2026-11-07.md#L49-L55) |
| Base Sepolia | USDC. [Card and spender contracts, lines 57–61](../../raw/stripe-issuing-stablecoin-cards-testing-2026-11-07.md#L57-L61) |
| Solana devnet | Devnet USDC mint. Derive the delegate with merchant ID `1`. [Program and mint, lines 63–67](../../raw/stripe-issuing-stablecoin-cards-testing-2026-11-07.md#L63-L67) · [Derivation note, line 82](../../raw/stripe-issuing-stablecoin-cards-testing-2026-11-07.md#L82) |

On EVM testnets approve the spender contract. Program-specific issuer contracts are reserved for mainnet in this guide. Use the archived examples for the dated targets and network settings. [November guide, lines 69–82](../../raw/stripe-issuing-stablecoin-cards-testing-2026-11-07.md#L69-L82)

## Simulate and reconcile

Use Stripe’s sandbox to simulate authorization, capture, refund and dispute events. Bridge handles simulated authorizations against the linked wallet, with real testnet submissions for non-custodial wallets. The guide directs checking the Authorization’s `crypto_transactions` and matching its transaction hash to the same testnet’s block explorer. The displayed confirmation is an example. The Stripe CLI forwarding example is separate local webhook testing. See [[source-stripe-issuing-stablecoin-cards-authorizations|authorization events and wallet movements]]. [November guide, lines 84–120](../../raw/stripe-issuing-stablecoin-cards-testing-2026-11-07.md#L84-L120)

## Raw Sources

- [[raw/stripe-issuing-stablecoin-cards-testing-2026-11-07|November 7, 2026 stablecoin-backed card testing guide]]
