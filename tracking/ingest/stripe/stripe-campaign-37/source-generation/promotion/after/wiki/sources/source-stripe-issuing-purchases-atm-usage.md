---
title: "Stripe Issuing — Use cards at automated teller machines (ATMs)"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/purchases/atm-usage"
raw_files:
  - "stripe-issuing-purchases-atm-usage-2026-11-07.md"
tags: [stripe, issuing, atm, authorizations]
---

## Access and restrictions

The November 7, 2026 [[stripe|Stripe]] guide says US-issued Issuing cards can withdraw ATM cash with account-level approval through Stripe support and a valid card PIN. The feature is disabled by default. A daily withdrawal maximum applies, and support can state the amount and work on an increase. The guide excludes withdrawals with UK- or EU-issued cards and excludes cash deposits with Stripe-issued cards (raw lines 9–13 and 25–29). See the [[raw/stripe-issuing-cards-pin-management-2026-11-07|PIN management guide]] for setup.

- [[source-stripe-issuing-stablecoin-cards-spending-restrictions]] — November 2026 Stripe guide — Spending restrictions and limits for stablecoin-backed cards.

## Authorization signals

The guide treats ATM withdrawals as standard [[stripe-issuing#Authorizations and transactions|Issuing transactions]], using the same real-time authorization webhook for approval or decline. The [[source-stripe-api-issuing-authorizations-object|Authorization object]] signals are merchant category code `6011` (Automated Cash Disburse), `verification_data.pin_check=match`, and a possible `amount_details.atm_fee` (raw lines 15–23).

## Fees and currency conversion

Stripe says it adds no ATM withdrawal fee of its own. ATM operator surcharges are passed through as part of the authorization amount if charged. An ATM may offer a choice between the local currency and the card’s default currency. The guide says the ATM typically marks up the conversion when the cardholder chooses the card’s default currency, and gives a US-issued card used in the EU as an example. It says neither Stripe nor the ATM operator applies a cash advance fee or APR for an ATM withdrawal. ATM operator charges and rules vary by market (raw lines 31–41).

## Raw Sources

- [[raw/stripe-issuing-purchases-atm-usage-2026-11-07|November 7, 2026 capture]]
