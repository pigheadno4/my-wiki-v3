---
title: "Stripe Issuing non-custodial wallet approvals with Bridge"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/bridge-stablecoin-cards/noncustodial-wallets"
raw_files:
  - "stripe-issuing-bridge-stablecoin-cards-noncustodial-wallets-2026-11-07.md"
tags: [stripe, issuing, stablecoins, bridge, wallets]
---

## Overview

For [[stripe|Stripe]] cards linked to a non-custodial wallet, Bridge pulls funds onchain at authorization without a separately prefunded card balance. The wallet owner must first grant the Stripe card contract an onchain allowance. The authorization hold can include reserves and fees. Link the wallet during Card creation using `crypto_wallet[type]=standard`. Stripe recommends creating the card first so Bridge associates the wallet address with the customer before approval (raw lines 7–26). See [[stripe-issuing#Funding|Issuing funding]], [[source-stripe-issuing-bridge-stablecoin-cards|Bridge-backed card setup]] and [[source-stripe-issuing-bridge-stablecoin-cards-hold-details|authorization holds]].

## Allowance and authorization

Stripe checks spending controls before checking the approval. It declines this purchase if the approval is inactive, the remaining allowance cannot cover the hold, or funds net of pending authorizations are insufficient. Changing card or Cardholder spending controls through Stripe does not require an onchain transaction. Increasing a low allowance requires another wallet-owner onchain transaction (raw lines 13–26).

## Chain-specific approvals

- **EVM, including Tempo.** Submit a fixed or unlimited ERC-20 approval or a fixed or unlimited Permit2 approval with a chosen expiry. Use the program-specific issuer contract address received during onboarding. The mainnet Stripe card contract table is a separate reference from that approval target. The guide routes to separate testnet addresses and Privy instructions (raw lines 13–15 and 28–79).
- **Solana.** Delegate the wallet's token account with SPL delegation to the Stripe program-derived address, derived from merchant ID, stablecoin mint and associated token account. For Card creation, `crypto_wallet[address]` takes the wallet owner address. The associated token account is used in deriving and granting the delegation (raw lines 81–130).

After confirmation, the guide recommends testing a purchase in a sandbox and inspecting the Authorization's `crypto_transactions` for Bridge's onchain submissions. The examples do not establish live entitlement, deployments, or a successful authorization. See [[source-stripe-issuing-bridge-stablecoin-cards-contract-security|card contract architecture and security]] for the separately described destination controls and [[stripe-stablecoin-payments#Product Support|stablecoin product scopes]] for other Stripe uses (raw lines 28–40 and 132–136).

- [[source-stripe-issuing-stablecoin-cards-testing]] — November 2026 Stripe guide — Test stablecoin-backed cards.

## Raw Sources

- [[raw/stripe-issuing-bridge-stablecoin-cards-noncustodial-wallets-2026-11-07|November 7, 2026 capture]]
