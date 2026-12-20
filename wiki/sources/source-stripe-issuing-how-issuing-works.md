---
title: "Stripe Issuing — How Issuing works"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/how-issuing-works"
raw_files:
  - "stripe-issuing-how-issuing-works-2026-11-07.md"
tags: [stripe, issuing, funding, treasury, cards]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes how to set up a [[stripe-issuing#Overview|card program]] with physical or virtual cards, programmatic spend controls and authorization decisions, and Visa, Mastercard or both. It lists the US, UK and many EEA countries. In the guide’s US example, the individual lives in the business’s country. For EU- or UK-established businesses, it describes individuals in EEA countries and the UK. Stablecoin-backed programs are separately described as reaching more than 60 countries across five named regions. See the [[source-stripe-issuing-global|geographic program guide]] for the local commercial market list and cross-border routes (raw lines 9–15).

## Commercial setup and integration choices

Commercial setup starts by checking eligibility with Stripe sales, choosing cards and a program, funding an Issuing balance, managing fraud and testing in a sandbox. Spending controls are optional in the setup list. The use-case table labels the bank-sponsored consumer credit or prepaid debit program private preview and the consumer or commercial stablecoin-funded card program public preview (raw lines 17–35).

The [[source-stripe-issuing-connect|Connect route]] covers cards for users outside the platform’s direct employment. The Treasury for platforms integration covers open-loop fiat or stablecoin wallets and is described as available only to US platforms and US connected accounts. The separate Bridge public-preview route names Bridge, Privy and other non-custodial wallets and just-in-time card funding (raw lines 37–49).

## Card funding architectures

| Funding source | Architecture in the guide |
| --- | --- |
| Connected-account Issuing balance | The balance attached to the connected account funds its cards. It can receive a transfer from that account’s Stripe balance or an external bank top-up and can pay out to an external bank. |
| Bridge-linked wallet | Cards draw from Bridge, Privy or another non-custodial wallet. The guide’s diagram shows Bridge pulling funds onchain from the linked wallet at authorization. |
| Treasury Financial Account | A commercial card can use the connected account’s Financial Account balance. The diagram shows a bank `InboundTransfer`. The guide says the platform and connected account can fund the account, and one connected account can have multiple Financial Accounts. |

In the described Issuing and Treasury connected-account models, the account has no Stripe-hosted Dashboard, and the platform owns requirements collection and loss liability. The guide calls this a Custom connected account. It says the described Financial Accounts use US bank partner routing numbers and that balances are eligible for FDIC pass-through insurance. That is the provider’s eligibility description for this branch. See the separate [[source-stripe-api-treasury-financial-accounts#Treasury v1 and v2 scope|Treasury version reference]] for API scope (raw lines 51–128).

Related implementation routes include [[source-stripe-issuing-adding-funds-to-your-card-program|adding Issuing funds]], [[source-stripe-issuing-bridge-stablecoin-cards#Card and wallet funding|Bridge wallet setup]] and [[stripe-issuing#Funding|Issuing funding references]].

- [[source-stripe-issuing-stablecoin-cards-for-financial-accounts]] — November 2026 Stripe guide — Stablecoin-backed cards for Stripe financial accounts.

- [[source-stripe-issuing-stablecoin-cards-funding-strategies]] — November 2026 Stripe guide — Choose a funding strategy for stablecoin-backed cards.

## Raw Sources

- [[raw/stripe-issuing-how-issuing-works-2026-11-07|November 7, 2026 capture]]
