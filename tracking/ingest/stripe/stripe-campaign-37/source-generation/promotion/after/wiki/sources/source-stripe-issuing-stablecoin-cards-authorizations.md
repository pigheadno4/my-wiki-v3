---
title: "Stripe Issuing — Stablecoin card authorizations and webhooks"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/stablecoin-cards/authorizations"
raw_files:
  - "stripe-issuing-stablecoin-cards-authorizations-2026-11-07.md"
tags: [stripe, issuing, stablecoins, authorizations, bridge, webhooks]
---

## Event sources

The November 7, 2026 [[stripe|Stripe]] [[stripe-issuing#Authorizations and transactions|Issuing]] guide pairs the [[source-stripe-issuing-purchases-authorizations|standard authorization lifecycle]] with Bridge wallet movements. Stripe sends `issuing_authorization.*` and `issuing_transaction.*` for purchase activity. Stripe sends `issuing_cardholder.created` when Bridge creates the Cardholder for an approved consumer customer. Bridge sends `customer.*` for onboarding, endorsement and verification changes. Configure the Stripe endpoint and Bridge customer category separately, and verify each event’s signature before acting. [November guide, lines 9–25](../../raw/stripe-issuing-stablecoin-cards-authorizations-2026-11-07.md#L9-L25)

## Wallet movement by stage

The guide’s movement table applies to cards linked to [[source-stripe-issuing-bridge-stablecoin-cards#Card and wallet funding|Bridge or non-custodial wallets]]. Stripe checks available funds and also checks active approval for non-custodial wallets. Bridge submits the initial hold pull. Stripe can emit `issuing_authorization.created` before onchain confirmation. [November guide, lines 27–43](../../raw/stripe-issuing-stablecoin-cards-authorizations-2026-11-07.md#L27-L43)

| Stage | Stripe event | Bridge wallet effect |
| --- | --- | --- |
| Authorization | `issuing_authorization.created` | Pull the hold amount. |
| Incremental authorization | `issuing_authorization.updated` | Pull the additional amount separately for each increment’s `request_history` entry. |
| Partial or full reversal | `issuing_authorization.updated` | Return the reversed amount. |
| Capture | `issuing_transaction.created` | Pull the shortfall or return excess after settlement. |
| Expiration | `issuing_authorization.updated` | Return the remaining held amount when the Authorization becomes `expired`. |

For certain merchant categories, reserves can increase the authorization hold. Any unused reserve returns after capture. Program cardholder fees can also be held at authorization. See [[source-stripe-issuing-bridge-stablecoin-cards-hold-details#Reserves and fee reversals|reserve and fee details]]. For reversal or refund of an authorization the guide describes an updated event with the new amount and asynchronous return to the linked wallet. Bridge may combine multiple refunds in one onchain transaction. Authorization and Transaction objects list the chain, amount, addresses and hash for their Bridge submissions in `crypto_transactions`. Use those details to reconcile with onchain data. [November guide, lines 31–59](../../raw/stripe-issuing-stablecoin-cards-authorizations-2026-11-07.md#L31-L59)

## Real-time decisions

Real-time authorizations start disabled. Ask a Stripe account manager to enable them, then configure the Dashboard endpoint to respond to `issuing_authorization.request` within two seconds. For non-custodial wallets the chain’s confirmation times must allow Bridge to submit within the authorization window. An endpoint approval can still be followed by Stripe’s decline, for example due to insufficient wallet funds or failed screening. Check `issuing_authorization.created` and `issuing_authorization.updated` for Stripe’s decision. A Stripe event’s arrival alone does not establish onchain confirmation. See the separate [[source-stripe-issuing-controls-real-time-authorizations|general real-time authorizations guide]]. [November guide, lines 39–43 and 61–69](../../raw/stripe-issuing-stablecoin-cards-authorizations-2026-11-07.md#L39-L69)

## Raw Sources

- [[raw/stripe-issuing-stablecoin-cards-authorizations-2026-11-07|November 7, 2026 stablecoin authorization and webhook guide]]
