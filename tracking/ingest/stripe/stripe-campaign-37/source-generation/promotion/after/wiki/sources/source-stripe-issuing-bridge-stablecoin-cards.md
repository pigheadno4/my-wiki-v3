---
title: "Stripe Issuing stablecoin-backed cards with Bridge"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/bridge-stablecoin-cards"
raw_files:
  - "stripe-issuing-stablecoin-cards-how-it-works-2026-11-07.md"
  - "stripe-issuing-bridge-stablecoin-cards-2026-11-07.md"
tags: [stripe, issuing, stablecoins, bridge, connect]
---

## Overview

In this [[stripe|Stripe]] Issuing program, Bridge verifies the customer and pulls funds from a linked wallet at authorization. The wallet may be a Bridge wallet, a Privy wallet or another non-custodial wallet. Program setup requires a signed addendum, Bridge developer credentials, a Stripe account and a funding strategy. Commercial use also requires a Connect platform. Stripe's onboarding app connects the Bridge and Stripe accounts and activates the program. The guide routes pre-live testing to linked Stripe and Bridge sandboxes (raw lines 7–28).

- [[source-stripe-issuing-stablecoin-cards]] — November 2026 Stripe guide — Stablecoin-backed card issuing.

## Consumer and commercial onboarding

Bridge approves a customer's `cards` endorsement after hosted KYC or API submission. The Bridge customer and its webhook events report endorsement status, with `issues` giving incomplete-endorsement details (raw lines 30–46).

- **Consumer.** On approval Bridge creates a read-only Stripe Cardholder, returns `stripe_cardholder_id`, and Stripe emits `issuing_cardholder.created`. Create the first card within 24 hours of approval. Missing that window revokes the endorsement and inactivates the Cardholder. Request endorsement again for the customer to confirm their information (raw lines 48–78).
- **Commercial.** After approving the `cards` endorsement, Bridge creates the business's connected account on the platform and returns `stripe_account_id`. It has Issuing capability without payments capability, so the Dashboard may show it as restricted. The platform creates each authorized user's Cardholder and Card in the connected-account context using `Stripe-Account`. Present the applicable sponsor bank terms and record each cardholder's acceptance date and IP. The Lead terms field is specific to the example (raw lines 80–106 and 131–159).

See [[stripe-issuing#Cardholders and cards|Issuing Cardholders and Cards]] and [[source-stripe-api-issuing-cardholders-create#Cardholder type and program requirements|Cardholder creation requirements]].

- [[source-stripe-issuing-stablecoin-cards-manage]] — November 2026 Stripe guide — Manage your stablecoin-backed card program.

- [[source-stripe-issuing-stablecoin-cards-onboarding]] — November 2026 Stripe guide — Onboard and launch a stablecoin-backed card program.

## Card and wallet funding

Create a USD Card and link the funding wallet using `crypto_wallet`. The stablecoin denomination is separate from the Card's USD currency. `bridge_wallet` links a custodial Bridge wallet; `standard` links a non-custodial wallet with onchain approval for the Stripe card contract. For a non-custodial Solana wallet, send the owner address so Bridge can derive the token account. Physical cards also need shipping. Wallet funding is separate from the Apple Pay and Google Pay eligibility described in the general [[source-stripe-api-issuing-cards-create#Card activation and wallet eligibility|Card Create reference]] (raw lines 108–129 and 162–193).

Fund a custodial Bridge wallet using the [Bridge Wallets API](https://apidocs.bridge.xyz/platform/wallets/overview). The card can draw from that wallet once the card is active. For non-custodial funding, configure onchain approval for the Stripe card contract. Stripe declines when that approval is inactive, the approved amount is lower than the purchase amount, or the wallet has insufficient funds. Linked sandboxes use real onchain submissions on test networks, allowing reconciliation without establishing any live payment or settlement outcome. See [[stripe-issuing#Funding|Issuing funding]], the linked [funding strategies](https://docs.stripe.com/issuing/stablecoin-cards/funding-strategies.md) and [stablecoin authorization guide](https://docs.stripe.com/issuing/stablecoin-cards/authorizations.md) for their own scopes (raw lines 195–211).

- [[source-stripe-issuing-stablecoin-cards-for-financial-accounts]] — November 2026 Stripe guide — Stablecoin-backed cards for Stripe financial accounts.

- [[source-stripe-issuing-stablecoin-cards-authorizations]] — November 2026 Stripe guide — Authorizations and webhooks for stablecoin-backed cards.

- [[source-stripe-issuing-stablecoin-cards-testing]] — November 2026 Stripe guide — Test stablecoin-backed cards.

## November 2026 stablecoin card roles and purchase lifecycle

The companion November 7, 2026 guide says Stripe provides the issuing and processing platform. A partner sponsor bank or a Stripe entity issues cards on Visa or Mastercard depending on the cardholder’s location. Bridge verifies people and businesses, grants the `cards` endorsement, moves funds onchain and generates monthly card statements. Privy optionally provides a non-custodial wallet and prebuilt consumer onboarding and card management components. Other supported non-custodial wallets can also link to cards. The separate [[source-stripe-issuing-stablecoin-cards-for-financial-accounts|financial-account funding path]] uses Stripe APIs and Dashboard. [Roles and funding paths, lines 9–43](../../raw/stripe-issuing-stablecoin-cards-how-it-works-2026-11-07.md#L9-L43)

For this integration, the Stripe API uses form-encoded requests and Bridge uses JSON. Use Bridge for onboarding, custodial wallet funding and statements. Use the Stripe APIs and Dashboard for commercial Cardholders, Cards, authorization and transaction monitoring, and disputes. In consumer programs Bridge creates and manages a read-only Cardholder and returns `stripe_cardholder_id`. In commercial programs Bridge creates the business’s connected account and returns `stripe_account_id`. The Connect platform creates Cardholders for the business’s authorized users using `Stripe-Account`. Card `crypto_wallet` identifies the funding wallet. Authorization and Transaction `crypto_transactions` list Bridge’s onchain pulls and returns for the relevant object. [APIs, mapping and program ownership, lines 45–79](../../raw/stripe-issuing-stablecoin-cards-how-it-works-2026-11-07.md#L45-L79)

Both program types can use Bridge or non-custodial wallets. Real-time authorizations are off by default and Stripe enablement depends on wallet type. For non-custodial wallets, the chain must confirm fast enough to qualify. In the purchase sequence, Stripe checks spending controls and sufficient wallet funds, plus active approval for a non-custodial wallet, before Bridge submits an onchain pull. Stripe sends `issuing_authorization.created` on approval. At capture Stripe creates a Transaction and Bridge pulls or returns the difference if capture and authorization amounts differ. Some merchant categories can have a reserve added at authorization. The purchase guide describes settlement in USD or OUSD, which is separate from the USD Card Create example above. See [[source-stripe-issuing-stablecoin-cards-authorizations|wallet movements and webhook timing]] and [[source-stripe-issuing-bridge-stablecoin-cards-hold-details|authorization reserves and fees]]. [Real-time and purchase lifecycle, lines 70–104](../../raw/stripe-issuing-stablecoin-cards-how-it-works-2026-11-07.md#L70-L104)

## Raw Sources

- [[raw/stripe-issuing-stablecoin-cards-how-it-works-2026-11-07|November 7, 2026 stablecoin card roles and purchase lifecycle guide]]
- [[raw/stripe-issuing-bridge-stablecoin-cards-2026-11-07|November 7, 2026 capture]]
