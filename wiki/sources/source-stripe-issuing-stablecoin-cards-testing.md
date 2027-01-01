---
title: "Stripe Issuing — Test stablecoin-backed cards"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/stablecoin-cards/testing"
raw_files:
  - "stripe-issuing-stablecoin-cards-testing-2026-12-29.md"
  - "stripe-issuing-stablecoin-cards-testing-2026-11-07.md"
tags: [stripe, issuing, stablecoins, bridge, sandbox, testnets]
---

## December 29, 2026 · Test stablecoin-backed cards

Connect a Stripe sandbox to a Bridge sandbox to simulate purchases against a card’s linked wallet. For non-custodial wallets, Bridge submits real testnet transactions that you can check against the authorization’s `crypto_transactions` field and a testnet block explorer.

- Enable Connect for commercial programs, request the Bridge customer’s `cards` endorsement and create commercial cardholders on the connected account Bridge creates. Cards funded from Stripe financial accounts require only a Stripe sandbox.
- Simulate a deposit for a Bridge wallet. For a non-custodial wallet, obtain test tokens and submit an ERC-20 approval to the EVM spender contract or derive the Solana devnet delegate using merchant ID `1` and the devnet USDC mint, then submit the Solana delegation. Program-specific issuer contracts are required only on mainnet.

November 7, 2026 (lines 112–118) showed local webhook forwarding with `stripe listen --forward-to` and stated no CLI minimum. December 29, 2026 (lines 112–120) requires Stripe CLI v1.51.0 or later for this local forwarding step and adds `--all-snapshot` to the example. Both captures retain the same sandbox, wallet approval and purchase verification instructions (lines 7–88).

Evidence — [[raw/stripe-issuing-stablecoin-cards-testing-2026-12-29|Test stablecoin-backed cards, December 29]] · Connect your sandboxes, lines 15–30. Create a test customer and card, lines 34–38. Fund a test wallet, lines 44–82. Simulate purchases, lines 86–110. Test webhooks, lines 114–120.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-issuing-stablecoin-cards-testing-2026-12-29|December 29, 2026 · Test stablecoin-backed cards]]

- [[raw/stripe-issuing-stablecoin-cards-testing-2026-11-07|November 7, 2026 stablecoin-backed card testing guide]]
