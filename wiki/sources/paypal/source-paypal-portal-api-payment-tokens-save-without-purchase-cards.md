---
title: "PayPal developer portal · Save cards with the Payment Method Tokens API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/payment-tokens/save-without-purchase/cards"
raw_files:
  - "paypal-new/api/payment-tokens/save-without-purchase/cards-2026-12-26.md"
  - "paypal-new/api/payment-tokens/save-without-purchase/cards-2026-07-15.md"
tags: [paypal, vault]
---

## Overview

Merchants in listed markets can save cards without a purchase through the server-side Payment Method Tokens v3 API and charge absent payers later through Orders v2. They need an existing Advanced Credit and Debit Card Payments integration, PayPal approval of their business account for that service and SAQ D PCI compliance (lines 17–89).

- Without verification, only format is checked. Smart authorization can place a minimal-value temporary hold that is not automatically voided (lines 109, 209–211).
- For 3D Secure, set `payment_source.card.verification_method` on the setup request. When the setup token reports `PAYER_ACTION_REQUIRED`, direct the payer to `approve` (lines 367–431). Merchants decide whether to convert an approved setup token after incomplete 3D Secure or failed AVS and CVV checks (lines 551–556).
- Some `confirm` examples use singular `payment-token` (lines 303, 458, 536). The conversion request uses plural `payment-tokens` (line 569). Use the resulting payment token ID as `payment_source.card.vault_id` for later orders (lines 645–685, 763–765).

## Changes since July 15, 2026

July line 341 described 3D Secure using the create-order field `payment_source.card.attributes.verification.method` and an order status, although July lines 346–364 showed a setup token request with `verification_method`. December line 367 identifies the card setup token request and setup token status instead, matching December lines 372–390 and 419–441.

## Related

- Company [[paypal]]
- Topic [[paypal-vault]]

## Raw Sources

- [[raw/paypal-new/api/payment-tokens/save-without-purchase/cards-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/api/payment-tokens/save-without-purchase/cards-2026-07-15|July 15, 2026 comparison snapshot]]
