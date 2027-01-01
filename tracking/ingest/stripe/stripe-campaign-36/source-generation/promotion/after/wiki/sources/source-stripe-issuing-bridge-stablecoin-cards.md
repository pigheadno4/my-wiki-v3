---
title: "Stripe Issuing stablecoin-backed cards with Bridge"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/bridge-stablecoin-cards"
raw_files:
  - "stripe-issuing-bridge-stablecoin-cards-2026-11-07.md"
tags: [stripe, issuing, stablecoins, bridge, connect]
---

## Overview

In this [[stripe|Stripe]] Issuing program, Bridge verifies the customer and pulls funds from a linked wallet at authorization. The wallet may be a Bridge wallet, a Privy wallet or another non-custodial wallet. Program setup requires a signed addendum, Bridge developer credentials, a Stripe account and a funding strategy. Commercial use also requires a Connect platform. Stripe's onboarding app connects the Bridge and Stripe accounts and activates the program. The guide routes pre-live testing to linked Stripe and Bridge sandboxes (raw lines 7–28).

## Consumer and commercial onboarding

Bridge approves a customer's `cards` endorsement after hosted KYC or API submission. The Bridge customer and its webhook events report endorsement status, with `issues` giving incomplete-endorsement details (raw lines 30–46).

- **Consumer.** On approval Bridge creates a read-only Stripe Cardholder, returns `stripe_cardholder_id`, and Stripe emits `issuing_cardholder.created`. Create the first card within 24 hours of approval. Missing that window revokes the endorsement and inactivates the Cardholder. Request endorsement again for the customer to confirm their information (raw lines 48–78).
- **Commercial.** After approving the `cards` endorsement, Bridge creates the business's connected account on the platform and returns `stripe_account_id`. It has Issuing capability without payments capability, so the Dashboard may show it as restricted. The platform creates each authorized user's Cardholder and Card in the connected-account context using `Stripe-Account`. Present the applicable sponsor bank terms and record each cardholder's acceptance date and IP. The Lead terms field is specific to the example (raw lines 80–106 and 131–159).

See [[stripe-issuing#Cardholders and cards|Issuing Cardholders and Cards]] and [[source-stripe-api-issuing-cardholders-create#Cardholder type and program requirements|Cardholder creation requirements]].

## Card and wallet funding

Create a USD Card and link the funding wallet using `crypto_wallet`. The stablecoin denomination is separate from the Card's USD currency. `bridge_wallet` links a custodial Bridge wallet; `standard` links a non-custodial wallet with onchain approval for the Stripe card contract. For a non-custodial Solana wallet, send the owner address so Bridge can derive the token account. Physical cards also need shipping. Wallet funding is separate from the Apple Pay and Google Pay eligibility described in the general [[source-stripe-api-issuing-cards-create#Card activation and wallet eligibility|Card Create reference]] (raw lines 108–129 and 162–193).

Fund a custodial Bridge wallet using the [Bridge Wallets API](https://apidocs.bridge.xyz/platform/wallets/overview). The card can draw from that wallet once the card is active. For non-custodial funding, configure onchain approval for the Stripe card contract. Stripe declines when that approval is inactive, the approved amount is lower than the purchase amount, or the wallet has insufficient funds. Linked sandboxes use real onchain submissions on test networks, allowing reconciliation without establishing any live payment or settlement outcome. See [[stripe-issuing#Funding|Issuing funding]], the linked [funding strategies](https://docs.stripe.com/issuing/stablecoin-cards/funding-strategies.md) and [stablecoin authorization guide](https://docs.stripe.com/issuing/stablecoin-cards/authorizations.md) for their own scopes (raw lines 195–211).

## Raw Sources

- [[raw/stripe-issuing-bridge-stablecoin-cards-2026-11-07|November 7, 2026 capture]]
