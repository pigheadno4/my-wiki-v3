---
title: "Stripe PaymentMethod creation from an Issuing Card"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/cards/create-payment-method"
raw_files:
  - "stripe-issuing-cards-create-payment-method-2026-11-07.md"
tags: [stripe, issuing, payment-methods, shared-payment-tokens]
---

## Overview

[[stripe|Stripe]] documents private-preview creation of a card PaymentMethod from an Issuing Card in the same Stripe account. The returned `pm_*` can be used in supported flows without retrieving the card number or CVC. Creating it leaves the Issuing Card's spend controls in effect (raw lines 7–15 and 31). See [[stripe-issuing#Cardholders and cards|Issuing Cards]].

## Server-side request and access

The account needs Issuing enabled, an existing same-account `ic_*`, and access to this private preview. From the server, call `POST /v1/payment_methods` at `2026-04-22.preview` with `type=card` and the Card ID in `card[issuing_card]`. Authenticate with a restricted key that has `payment_method_write`. The guide says Stripe rejects `card[issuing_card]` as an unknown parameter if preview access is missing (raw lines 11–31).

## Separate seller credential

A seller-facing credential requires a separate Shared Payment Token issuance with the seller profile and amount, currency, expiry and supported-flow scope. PaymentMethod creation alone does not create the token or grant seller access to the card. See [[stripe-shared-payment-tokens#Agent Flow|Shared Payment Token agent flow]] and [[source-stripe-issuing-agents-programmatic-checkout|Issuing programmatic checkout]] (raw lines 31–35).

## Raw Sources

- [[raw/stripe-issuing-cards-create-payment-method-2026-11-07|November 7, 2026 capture]]
