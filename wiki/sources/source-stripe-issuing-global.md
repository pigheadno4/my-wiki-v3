---
title: "Stripe Issuing — Use Stripe Issuing in different countries"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/global"
raw_files:
  - "stripe-issuing-global-2026-11-07.md"
tags: [stripe, issuing, cards, stablecoins]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes three geographic models for [[stripe-issuing#Overview|Issuing]] programs. It reports 24 local commercial countries and describes early access for two cross-border options, multinational programs and stablecoin-backed cards (raw lines 9–18).

## Local issuing

The issuer and Stripe platform are in the same region as the connected account and cardholder. Stripe gives a European business issuing to EEA companies or individuals as an example. Locally issued cards can be used wherever the applicable Visa or Mastercard network is accepted. Card currency is CAD, USD, EUR or GBP according to the platform’s location, with automatic conversion when needed. Stripe directs platforms to contact it for local commercial program setup (raw lines 20–26).

The listed markets are AT, BE, BG, CA, CY, DE, EE, ES, FI, FR, GB, GR, HR, IE, IT, LT, LU, LV, MT, NL, PT, SI, SK and US (raw lines 28–51).

## Cross-border issuing and multinational programs

The cross-border guide describes a single program spanning markets, with local card ranges, interchange and fees, and access to USD balances. It presents reduced cross-border fees as a program benefit. The enterprise multinational route supports Visa’s Multinational Program and Mastercard’s Extension of Area of Use. The guide reports coverage in over 40 countries for subsidiaries of US multinationals where the US multinational is already an account holder (raw lines 53–72).

## Stablecoin-backed cards in public preview

Stripe describes prepaid or debit cards backed by stablecoin balances in more than 60 countries across the US, Latin America, the Caribbean, Africa and Asia. The stablecoin section calls this public preview and directs platforms to Stripe sales for access. The guide reports broad regional scope for this option and a count for the multinational option. The capture leaves individual cross-border markets, supported assets and networks, and account-level eligibility to separate references (raw lines 13–16 and 70–80).

See [[raw/stripe-issuing-stablecoin-cards-2026-11-07|the stablecoin card implementation guide]] and [[raw/stripe-stablecoins-availability-2026-11-07|the supported asset and network reference]]. [[source-stripe-issuing-bridge-stablecoin-cards#Overview|Bridge-backed card setup]] provides a separately reviewed implementation. [[source-stripe-stablecoin-payments#Buyer eligibility, business eligibility and currencies|Stablecoin checkout eligibility]] covers the customer payment product.

- [[source-stripe-issuing-stablecoin-cards]] — November 2026 Stripe guide — Stablecoin-backed card issuing.

## Raw Sources

- [[raw/stripe-issuing-global-2026-11-07|November 7, 2026 capture]]
