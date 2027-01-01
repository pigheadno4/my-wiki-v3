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

Merchants can save cards without a purchase through the server-side Payment Method Tokens v3 API and charge absent payers later through Orders v2. Listed markets, an existing Advanced Credit and Debit Card Payments integration, PayPal business account approval for that service and SAQ D PCI compliance govern this flow (lines 17–89).

- Smart authorization can place a temporary minimal-value hold that is not automatically voided (lines 209–211).
- For 3D Secure, set `payment_source.card.verification_method` on the setup request. Route the payer through `approve` when the setup token reports `PAYER_ACTION_REQUIRED`. Approval can coexist with failed AVS and CVV checks. Merchants decide whether to convert the approved setup token (lines 367–431, 551–556).
- Some `confirm` examples use singular `payment-token` (lines 303, 458, 536). The conversion request uses plural `payment-tokens` (line 569). Use the resulting payment token ID as `payment_source.card.vault_id` for later orders (lines 645–685).

## Changes since July 15, 2026

July line 341 described 3D Secure using the create-order field `payment_source.card.attributes.verification.method` and an order status, although its example posted a setup token request with `verification_method` (July lines 346–364). December line 367 identifies the card setup request and setup token status instead, matching the example at December lines 372–390.

## Related

- Company [[paypal]]
- Topic [[paypal-vault]]

## Raw Sources

- [[raw/paypal-new/api/payment-tokens/save-without-purchase/cards-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/api/payment-tokens/save-without-purchase/cards-2026-07-15|July 15, 2026 comparison snapshot]]
