---
title: "PayPal developer portal · Save cards with the Orders API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/orders-v2/save-with-purchase/cards"
raw_files:
  - "paypal-new/api/orders-v2/save-with-purchase/cards-2026-12-26.md"
  - "paypal-new/api/orders-v2/save-with-purchase/cards-2026-07-15.md"
tags: [paypal, vault]
---

## Overview

Merchants can save a payer’s credit or debit card during checkout through Orders v2 for later reuse. The guide requires an existing Expanded Checkout integration and PayPal approval for card processing. Passing card data requires PCI SAQ D despite the opening SAQ A wording. See lines 18–77 for supported markets and prerequisites. The eligibility steps cover PayPal Wallets and Venmo. Enable vaulting for sandbox and production, though the dashboard steps cover sandbox only (lines 91–110).

The server example requests `ON_SUCCESS` vaulting and conditional 3D Secure (lines 112–148). After authorization or capture, store `vault.id` when `VAULTED`. Payment success can precede vaulting. For `APPROVED`, subscribe to `VAULT.PAYMENT-TOKEN.CREATED` and retrieve the vault ID from `resource.id` after saving (lines 268–301, 363).

## Changes since July 15, 2026

December lines 18–70 present the same markets as July lines 13–51 in a regional component, and December line 77 names Expanded Checkout where July line 58 described advanced credit and debit card payments. December lines 99–110 explicitly separate sandbox instructions from the broader enablement guidance in July lines 80–87, and December line 180 corrects the customer ID JSON syntax in July line 157.

## Related

- Company [[paypal]]
- Topic [[paypal-vault]]

## Raw Sources

- [[raw/paypal-new/api/orders-v2/save-with-purchase/cards-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/api/orders-v2/save-with-purchase/cards-2026-07-15|July 15, 2026 comparison snapshot]]
