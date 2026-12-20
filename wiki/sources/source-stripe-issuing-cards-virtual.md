---
title: "Stripe Issuing virtual card creation and credential access"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/cards/virtual"
raw_files:
  - "stripe-issuing-cards-virtual-2026-11-07.md"
tags: [stripe, issuing, virtual-cards, card-credentials]
---

## Overview

The November 2026 [[stripe|Stripe]] guide describes immediate virtual Card generation and links separately to Cardholder setup, Card creation and activation. See [[source-stripe-api-issuing-cards-create#Card activation and wallet eligibility|Card Create and activation]] for the API requirements and [[stripe-issuing#Cardholders and cards|Issuing Cardholders and Cards]] for the object routes (raw lines 9–15).

## Display and credential retrieval

Stripe recommends limited retrieval using the Dashboard or [[source-stripe-issuing-elements|Issuing Elements]]. Stripe.js Issuing Elements can display a virtual card to its Cardholder without sending the details through the platform's servers. In this guide, information obtained through the API or Dashboard export should be kept in a password manager or otherwise encrypted (raw lines 17–23).

The guide describes full unredacted number and CVC as omitted unless explicitly expanded on Retrieve a Card. It scopes live access to virtual cards and says physical-card credentials are retrievable only in sandboxes. The dated [[source-stripe-api-issuing-cards-object#Virtual-card credential fields|Card Object]] describes the same expanded fields as virtual-only. The [[source-stripe-api-issuing-cards-retrieve#Example and expansion|Retrieve example]] does not exercise credential expansion. The physical-card sandbox exception therefore remains scoped to the product guide rather than reconciled across the references (raw lines 21–32).

## Program and wallet scope

The dated Stripe guide says generating virtual cards for one's own use does not require attaining PCI-DSS compliance for Issuing activity. Generating cards for users can place the integrating entity in Service Provider scope, and the guide says Service Providers must be compliant. It treats payment acceptance obligations as additional. The capture also lists Apple Pay, Google Pay and Samsung Pay with region-dependent lead times and possible Stripe coordination. Its dated per-card prices are USD 0.10 for the US, GBP 0.10 for the UK and EUR 0.10 for the EU (raw lines 34–46).

## Raw Sources

- [[raw/stripe-issuing-cards-virtual-2026-11-07|November 7, 2026 capture]]
