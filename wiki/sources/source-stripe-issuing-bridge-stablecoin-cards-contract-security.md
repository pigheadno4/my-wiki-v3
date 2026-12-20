---
title: "Stripe Issuing stablecoin card contract architecture and security"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/bridge-stablecoin-cards/contract-security"
raw_files:
  - "stripe-issuing-bridge-stablecoin-cards-contract-security-2026-11-07.md"
tags: [stripe, issuing, stablecoins, bridge, security]
---

## Overview

This November 2026 [[stripe|Stripe]] guide describes non-custodial wallet funding for stablecoin-backed Issuing cards. The wallet owner authorizes the Stripe-controlled contract to pull funds at card authorization. Stripe says funds remain in each user's own wallet until that debit, approval is confined to one Issuing program, and funds can go only to that program's fixed Stripe-controlled wallet. Moving funds out of that destination requires signatures from multiple Stripe employees (raw lines 9–24). See [[source-stripe-issuing-bridge-stablecoin-cards|Bridge-backed cards]] and [[stripe-issuing#Funding|Issuing funding]].

## Approval and debit scope

The contract creates a dedicated approval address per program. Wallets granting approval to the same program use that program's address, and another program cannot use those approvals. The diagrams use EVM terminology and illustrative addresses. The guide identifies a program-derived address as the Solana analogue; it does not map the EVM approval standards to Solana (raw lines 11–11 and 25–46).

Stripe describes one-time ERC-20 approval for a fixed or unlimited amount and one-time Permit2 approval for a fixed or unlimited amount with expiry. At authorization Stripe instructs the contract to debit the cardholder's wallet directly to the designated Stripe wallet. The contract blocks alternate destinations according to the guide. See [[source-stripe-issuing-bridge-stablecoin-cards-noncustodial-wallets|wallet approval setup]] for the separate configuration path and [[stripe-issuing#Authorizations and transactions|Issuing authorization context]] (raw lines 48–63).

## Security review evidence

Stripe states that its contracts undergo an internal security review and an independent smart-contract audit before production. The capture provides an architecture description and diagrams. It contains no code, production addresses, signer quorum, audit report or observed authorization and transfer (raw lines 25–46 and 55–67).

## Raw Sources

- [[raw/stripe-issuing-bridge-stablecoin-cards-contract-security-2026-11-07|November 7, 2026 capture]]
