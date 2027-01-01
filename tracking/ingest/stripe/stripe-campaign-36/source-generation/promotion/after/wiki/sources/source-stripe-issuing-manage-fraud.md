---
title: "Stripe Issuing — Manage fraud with Stripe Issuing controls and tools"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/manage-fraud"
raw_files:
  - "stripe-issuing-manage-fraud-2026-11-07.md"
tags: [stripe, issuing, fraud, disputes]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] Issuing guide distinguishes unauthorized card transactions, fraudulent account creation and account takeover. It focuses on transaction fraud, which the guide says often poses the greater Issuing risk. Stripe reports that most users file fraud disputes on 0.1% or less of transaction volume, with substantial variation by industry, region, business model and card activity (raw lines 9–34).

## Loss liability by transaction context

Stripe describes potential loss liability for the merchant, issuing user or, rarely, cardholder. The issuer remains responsible where it is deemed liable. The guide gives these general assignments (raw lines 36–53).

| Transaction context | Guide description |
| --- | --- |
| Card-present | The issuer generally bears liability. The guide assigns it to the merchant for manually entered card numbers or a chip card used at a magnetic-stripe-only terminal. It says issuer liability remains when a chip-capable terminal uses the stripe. |
| Card-not-present and 3D Secure | Stripe says a merchant-triggered 3DS flow usually shifts liability to the issuer even when 3DS is disabled on the cards. The separate authentication description says the actual checkout verification requires the merchant to request 3DS and the Issuing program to enable it. |
| Card-not-present and named wallets | The guide says Apple Pay or Google Pay use with a Stripe Issuing card shifts liability to the issuer regardless of 3DS. |

The assignments are Stripe’s dated program guidance. An individual dispute depends on the transaction and verification context (raw lines 36–53, 75–79 and 133–137).

## Preventive and real-time controls

Stripe identifies KYC or KYB and Card- or Cardholder-level spending controls as proactive measures. Spending controls can limit transaction amount or recurring spend or block countries and merchant categories. The guide recommends 3DS for online authentication. Its default Stripe Defense Layer attempts to limit high-risk or card-testing authorizations and usually affects fewer than 0.5% of authorizations in the guide’s description. Those additive defenses leave liability unchanged (raw lines 59–89).

Stripe also documents an [[stripe-issuing#Authorizations and transactions|authorization webhook]] for applying the platform’s real-time decision logic. SMS fraud challenges allow a cardholder to confirm a purchase and then retry. Checkout verification comparisons can flag mismatched security code, expiry, address, postal code or entered PIN. See [[source-stripe-radar-issuing#Summary|Radar for Issuing]] for its separate risk scoring interface (raw lines 91–115).

## Incident response and program monitoring

The guide describes [[stripe-issuing#Wallet tokens|wallet token controls]], temporary deactivation of a suspected card during investigation, reactivation if the activity was authorized and immediate cancellation after confirmed misuse. Visa or Mastercard fraud disputes can be filed through the Dashboard or API with the fraud reason. Recovery is uncertain and resolution can take time. See [[source-stripe-api-issuing-disputes#Overview|issuer dispute operations]] and [[stripe-issuing#Disputes|Issuing dispute references]] (raw lines 117–137).

The guide says Stripe considers adjustments to defaults, such as 3DS rules or transaction caps, case by case, with the issuing user responsible for additional risk. It also advises educating cardholders about monitoring transactions, safe card use and promptly canceling lost or stolen cards. Leading indicators include verification declines, authorization rates, geographic and merchant category patterns and force captures. Lagging indicators include disputed spend, dispute win/loss rates, absolute dispute losses and acquiring businesses with the highest disputed transaction share (raw lines 139–182).

## Raw Sources

- [[raw/stripe-issuing-manage-fraud-2026-11-07|November 7, 2026 capture]]
