---
title: "Stripe Issuing virtual card creation and credential access"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/cards/virtual"
raw_files:
  - "stripe-issuing-cards-virtual-2026-12-29.md"
  - "stripe-issuing-cards-virtual-2026-11-07.md"
tags: [stripe, issuing, virtual-cards, card-credentials]
---

## December 29, 2026 · Virtual cards with Issuing

Create a Stripe Issuing virtual card in the Dashboard or through the Issuing Cards API with `type` set to `virtual`. The guide describes immediate generation and availability for use after creation and links separately to cardholder setup, card creation and activation.

- Stripe recommends the Dashboard or Issuing Elements for retrieving card details. Issuing Elements displays them to cardholders without passing them through your servers. Store API results or Dashboard exports in a password manager or otherwise encrypt them. Only `Retrieve a card` returns the full `number` and `cvc` when explicitly expanded. Live access is limited to virtual cards. The guide allows physical-card retrieval only in sandboxes.
- Generating virtual cards for your own use does not require PCI-DSS compliance for Issuing activity. Generating them for users may make you a Service Provider, which requires compliance. Stripe payment acceptance carries additional obligations.

On November 7, 2026, line 13 directed API users to the Cardholders API. On December 29, 2026, line 13 directs them to Issuing Cards Create and specifies `type=virtual`. Both retain the Dashboard route and immediate generation after creation (lines 13–15). The retrieval example changes only the card ID placeholder from `ISSUINGCARD_ID` to `CARD_ID` (both captures, lines 25–31).

Evidence — [[raw/stripe-issuing-cards-virtual-2026-12-29|Virtual cards with Issuing, December 29]] · December 29, 2026, lines 11–15 for creation, 17–32 for display and credential retrieval, 34–38 for PCI-DSS, 40–46 for regional wallet lead times and per-card prices.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 2026 [[stripe|Stripe]] guide describes immediate virtual Card generation and links separately to Cardholder setup, Card creation and activation. See [[source-stripe-api-issuing-cards-create#Card activation and wallet eligibility|Card Create and activation]] for the API requirements and [[stripe-issuing#Cardholders and cards|Issuing Cardholders and Cards]] for the object routes (raw lines 9–15).

## Display and credential retrieval

Stripe recommends limited retrieval using the Dashboard or [[source-stripe-issuing-elements|Issuing Elements]]. Stripe.js Issuing Elements can display a virtual card to its Cardholder without sending the details through the platform's servers. In this guide, information obtained through the API or Dashboard export should be kept in a password manager or otherwise encrypted (raw lines 17–23).

The guide describes full unredacted number and CVC as omitted unless explicitly expanded on Retrieve a Card. It scopes live access to virtual cards and says physical-card credentials are retrievable only in sandboxes. The dated [[source-stripe-api-issuing-cards-object#Virtual-card credential fields|Card Object]] describes the same expanded fields as virtual-only. The [[source-stripe-api-issuing-cards-retrieve#Example and expansion|Retrieve example]] does not exercise credential expansion. The physical-card sandbox exception therefore remains scoped to the product guide rather than reconciled across the references (raw lines 21–32).

## Program and wallet scope

The dated Stripe guide says generating virtual cards for one's own use does not require attaining PCI-DSS compliance for Issuing activity. Generating cards for users can place the integrating entity in Service Provider scope, and the guide says Service Providers must be compliant. It treats payment acceptance obligations as additional. The capture also lists Apple Pay, Google Pay and Samsung Pay with region-dependent lead times and possible Stripe coordination. Its dated per-card prices are USD 0.10 for the US, GBP 0.10 for the UK and EUR 0.10 for the EU (raw lines 34–46).

## Raw Sources

- [[raw/stripe-issuing-cards-virtual-2026-12-29|December 29, 2026 · Virtual cards with Issuing]]

- [[raw/stripe-issuing-cards-virtual-2026-11-07|November 7, 2026 capture]]
