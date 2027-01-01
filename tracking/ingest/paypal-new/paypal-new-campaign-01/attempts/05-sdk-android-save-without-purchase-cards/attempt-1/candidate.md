---
title: "PayPal developer portal · Save cards for purchase later with the Android SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/android/save-without-purchase/cards"
raw_files:
  - "paypal-new/sdk/android/save-without-purchase/cards-2026-12-26.md"
  - "paypal-new/sdk/android/save-without-purchase/cards-2026-07-15.md"
tags: [paypal, android-sdk]
---

## Overview

Merchants can save cards without checkout and charge payers later without their presence. The guide lists 35 markets and four card brands. Merchants need unique payer identification, an existing Advanced Credit and Debit Card Payments integration, PayPal business account approval and Vault enabled (lines 16–83, 95–102).

The server creates a setup token with an empty card, reusing `customer.id` for returning payers with saved methods. Android `CardClient.vault()` attaches the card and launches 3D Secure when needed. On approval, the server exchanges the setup token ID for a payment token (lines 126–291).

Keep payment token IDs server-side and map separate client IDs (line 301). The returning-payer JSON lacks a comma before `customer` (lines 166–167). The unpinned listener example does not establish SDK v3 compatibility (lines 106–110, 253–265).

## Changes since July 15, 2026

July described `cardClient.vault()` as processing payment (July lines 263–265). December describes attaching the card to the setup token (December line 250), retaining the separate server-side payment token exchange (July lines 274–276, 285–312 and December lines 257–259, 268–291).

## Related

- Company [[paypal]]
- Topic [[paypal-android-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/android/save-without-purchase/cards-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/sdk/android/save-without-purchase/cards-2026-07-15|July 15, 2026 comparison snapshot]]
