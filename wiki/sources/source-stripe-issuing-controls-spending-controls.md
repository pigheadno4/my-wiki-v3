---
title: "Stripe Issuing — Spending controls"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/controls/spending-controls"
raw_files:
  - "stripe-issuing-controls-spending-controls-2026-11-07.md"
tags: [stripe, issuing, spending-controls, cards, authorizations]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes `spending_controls` on Issuing Cards and Cardholders at creation or update. It covers category, merchant-country, and card-presence allow lists, block lists, and amount limits. Allow lists block values outside the list. Block lists permit other values for that dimension. The guide also describes private-preview merchant ID controls for existing Issuing users and directs them to Stripe for access. Its parameter table does not name a merchant ID field (raw lines 5–23).

See [[stripe-issuing#Cardholders and cards]], the [[source-stripe-api-issuing-cards-object#April 2026 Dahlia Issuing card presence spending controls|dated Card presence fields]], and the [[source-stripe-api-issuing-cardholders-object#Overview|Cardholder object scope]] for separate field and release context.

- [[source-stripe-issuing-stablecoin-cards-spending-restrictions]] — November 2026 Stripe guide — Spending restrictions and limits for stablecoin-backed cards.

## Limits and aggregation

- Specify amount in the card currency's smallest unit. Other currencies are converted for evaluation, and date-based intervals start at midnight UTC. Omitted categories apply the amount limit to all categories. Category allow and block lists control access to merchant categories separately (raw lines 27–37, 48–52).
- The dated guide gives a **USD 500 daily default** for a newly created Card without `spending_limits`. It also gives an **unconfigurable USD 10,000 default per authorization**, in addition to configured limits. The guide separately directs customers to Support to disable automatic defaults. For stablecoin-backed Cards, the USD 10,000 figure applies only to commercial programs, and Stripe sets consumer program limits according to program risk (raw lines 39–44).
- Card limits aggregate across the replacement chain, and Cardholder limits apply across all the holder’s cards. The most restrictive overlapping control applies. Aggregation is best effort with a possible 30-second delay, and later tips or fees can exceed a limit (raw lines 46–54).

## Authorization order and examples

Spending controls run before real-time authorization. A decline at that stage can suppress `issuing_authorization.request` and produce a declined `issuing_authorization.created` event. See [[stripe-issuing#Authorizations and transactions]] and [[source-stripe-issuing-controls-real-time-authorizations|the direct real-time response guide]] (spending controls raw line 25).

The captured API examples illustrate a monthly all-card Cardholder limit, a Card category restriction combined with a per-authorization amount, a category-specific weekly amount, and a presence block. The guide also locates the Dashboard editor on the Card or Cardholder details page (raw lines 56–105).

## Raw Sources

- [[raw/stripe-issuing-controls-spending-controls-2026-11-07|November 7, 2026 capture]]
