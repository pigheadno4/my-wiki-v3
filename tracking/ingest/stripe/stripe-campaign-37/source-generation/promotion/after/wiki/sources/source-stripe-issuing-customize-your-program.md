---
title: "Stripe Issuing — Customize your card program"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/customize-your-program"
raw_files:
  - "stripe-issuing-customize-your-program-2026-11-07.md"
tags: [stripe, issuing, bin, card-programs, funding, rewards]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes program-level BIN, card product, network, funding, and benefit choices. It points to Issuing settings in the Dashboard for program details. See [[stripe-issuing#Overview]] for Issuing resources and the separate [[source-stripe-api-issuing-cards-object|Card object reference]] for per-card fields (program guide raw lines 5–17).

- [[source-stripe-issuing-stablecoin-cards]] — November 2026 Stripe guide — Stablecoin-backed card issuing.

## BIN and card product

| BIN option | Issued-card limit in the guide | Setup scope |
| --- | --- | --- |
| Shared BIN | Unlimited | Default option. Stripe keeps program data logically separate. |
| Dedicated range on a shared BIN | 1,000,000 | Exclusive range with support for ALM or ALP use cases. Extra configuration, associated costs, and an additional 30–45 business days. |
| Dedicated BIN | 10,000,000 | Program-specific network configuration subject to availability, one-time setup and possible support fees, possible underutilization fees, and an additional 55–130 business days. |

The guide directs Issuing customers to Stripe Sales for both dedicated options and describes a network and sponsor-bank licensing arrangement. Lead times depend on network, geography, wallet, tokenization, physical card, and product requirements (raw lines 11–42).

Product types include Business and Business Signature or Infinite, Commercial Corporate, Fleet and Purchasing, virtual-only Travel, Consumer Debit and Prepaid, and Consumer Credit. The product type can affect transaction enrichment: fleet data can include fuel and odometer information, corporate data can include travel and lodging fields, and purchasing data can include item quantities. The guide says some product combinations require different BINs (raw lines 44–80).

## Networks and US funding types

Stripe lists Visa and Mastercard. The onboarding selection becomes the default network, with Stripe Support as the change route. The guide gives a separate private preview for simultaneous Visa and Mastercard issuing (raw lines 82–90).

The US funding matrix distinguishes preloaded balances, balances linked to external credit, and the private-preview [[raw/stripe-issuing-stablecoin-cards-2026-11-07|stablecoin-backed program guide]]. Available combinations depend on network and card product. The guide lists supported Visa debit or prepaid products in the stablecoin column and directs Mastercard users to Support to confirm availability. See [[stripe-issuing#Funding]] for other funding routes (raw lines 92–103).

## Benefits, required services, and rewards

- Included benefits depend on product eligibility, region, issuer, network, BIN and program configuration. **Visa Business Signature requires a rewards program and Visa review and approval**, with Stripe assistance described in the guide. Inquiry service, lost or stolen card reporting, and emergency replacement and cash disbursement are required when the applicable network and product require them (raw lines 105–146).
- Optional benefits use a third-party network partner and require confirmation from Stripe or that partner before enrollment takes effect. Some benefits may incur usage-based fees. The guide calls for card-network review and approval of benefit and reward materials or terms before publication and launch, with an approximate 10–15-business-day review (raw lines 148–204).
- An incremental cashback program is a separate rewards option across eligible card programs. The guide describes Rewards as a Service for configuring, funding, and distributing rewards, including reward reversals associated with refunds. See the linked network terms and Support pages in the capture for package and enrollment specifics (raw lines 105–140, 194–210).

## Raw Sources

- [[raw/stripe-issuing-customize-your-program-2026-11-07|November 7, 2026 capture]]
