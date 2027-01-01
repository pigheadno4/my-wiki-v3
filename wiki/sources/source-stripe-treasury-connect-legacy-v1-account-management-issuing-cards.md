---
title: "Stripe — Working with Issuing cards in Treasury for platforms v1"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/account-management/issuing-cards"
raw_files:
  - "stripe-treasury-connect-legacy-v1-account-management-issuing-cards-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide described how connected accounts could issue physical and virtual cards funded by a financial account under legacy Treasury for platforms v1. Stripe warned against building new v1 integrations because v1 lacked many features introduced in Treasury for platforms v2 (L5–L11, L19–L23).

## Key takeaways and detail locators

- The Accounts v2 API did not support Issuing workflows. For accounts created with Accounts v2, platforms could use Accounts v1 to manage the `treasury` and `card_issuing` capabilities (L13–L17).
- Platforms had to request the connected account’s `card_issuing` capability and provide onboarding information. The example also requested `treasury` and `transfers`. A successful response listed the requested capabilities as `active` (L21–L33).
- Platforms also had to request the financial account’s `card_issuing` feature if they had not already done so. A successful response could list features in either `active_features` or `pending_features` (L35–L45).
- Once the `card_issuing` capability was active, sellers and service providers who owned connected accounts could create cardholders and cards. Card issuance was available only through the API. A cardholder could be an individual or a company (L47–L51).
- The `/v1/issuing/cards` request assigned the card to a cardholder and its funding account through the `cardholder` and `financial_account` parameters. The example used an active virtual card denominated in USD (L76–L89).
- Restricting `outbound_flows` on the associated financial account prevented authorizations on the card (L99).
- The guide linked to separate instructions for handling authorizations, simulating purchases in testing, reviewing transaction types, handling captures and refunds, and managing disputes (L91–L97, L101–L109).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-account-management-issuing-cards-2026-11-07|treasury/connect/legacy/v1/account-management/issuing-cards · 2026-11-07]]
