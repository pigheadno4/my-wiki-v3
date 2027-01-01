---
title: "Stripe Issuing physical cards and launch options"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/cards/physical"
raw_files:
  - "stripe-issuing-cards-physical-2026-11-07.md"
tags: [stripe, issuing, physical-cards, personalization]
---

## Overview

The November 2026 [[stripe|Stripe]] guide compares standard and custom physical-card launch paths. See [[stripe-issuing#Physical cards and personalization|physical cards and personalization]], [[source-stripe-issuing-cards-choose-bundle|bundle choices]], and the separate [[source-stripe-issuing-cards-physical-ship-cards|physical card shipping guide]].

## Standard cards

Create a design in the Issuing Dashboard Designs tab, choose black or white and add a company logo. Stripe says issuance is possible in as little as two days after onboarding. Its illustrative schedule shows Day 1 selection, Day 2 Stripe review for network requirements and Day 3 issuance. The capture lists per-card prices of USD 3.50 in the US, GBP 3.50 in the UK and EUR 3.50 in the EU, with separate shipping costs by region (raw lines 11–29 and 52–58).

## Custom cards

Custom cards require at least 2,500 cards per order. Stripe describes guided design sessions, customization of materials and packaging, and design-dependent pricing. It gives a typical 8–10 weeks depending on complexity and recommends standard cards for a pilot while custom cards are in progress (raw lines 31–50).

Cards must be manufactured, tested and stocked before printing and shipping. The timeline illustrates design in week 1, Stripe ordering in week 2, the card manufacturer receiving network approval and beginning manufacture in week 3, Stripe testing in week 8, and issuance in week 10. These are guide milestones. The capture supplies no fixed manufacturing or shipping commitment (raw lines 60–70). See [[source-stripe-api-issuing-physical-bundles-object#Availability and fulfillment|Physical Bundle states]] and [[source-stripe-api-issuing-personalization-designs|Personalization Design API]] for the separate object lifecycle.

## Wallets and end-user support

The guide lists Apple Pay, Google Pay and Samsung Pay representations of physical cards. Wallet lead times vary by region and may require working with Stripe. A cardholder contacts the business or platform that issued the card, and the platform contacts Stripe Support (raw lines 72–81).

## Raw Sources

- [[raw/stripe-issuing-cards-physical-2026-11-07|November 7, 2026 capture]]
