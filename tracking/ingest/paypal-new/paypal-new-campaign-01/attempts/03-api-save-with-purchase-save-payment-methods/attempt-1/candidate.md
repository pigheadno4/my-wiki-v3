---
title: "PayPal developer portal · Save cards and PayPal with the Payment Method Tokens API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/save-with-purchase/save-payment-methods"
raw_files:
  - "paypal-new/api/save-with-purchase/save-payment-methods-2026-12-26.md"
  - "paypal-new/api/save-with-purchase/save-payment-methods-2026-07-15.md"
tags: [paypal, vault]
---

## Overview

Merchants can save cards or PayPal Wallets without a purchase using Payment Method Tokens v3, exchange an approved setup token for a permanent payment token, then use its ID as `vault_id` in Orders v2 even when the payer is absent (lines 18–20, 315–375).

- Enable sandbox and production vaulting. Cards require Expanded Checkout and SAQ D PCI compliance. Sandbox testing can continue during PayPal and Venmo eligibility review. Existing Billing Agreements API users should contact PayPal support (lines 88–155).
- PayPal requires one-time billing agreement approval. Lines 161–164 place it before setup token creation, but lines 181 and 227–242 describe approval afterward. The PayPal setup token expires after three days.
- Despite line 26, 3D Secure requires cardholder authentication (lines 244–252, 311).
- Collect risk data for every customer-initiated transaction using PayPal or Venmo payment tokens. Missing data makes declines likely (line 368).

## Changes since July 15, 2026

July lines 92–104 describe Live dashboard setup. December lines 113–141 explicitly cover both environments and add sandbox instructions for Accept payments and Vault. The country list is unchanged from July lines 27–65 to December lines 34–86, which present it in an encoded regional component.

## Related

- Company [[paypal]]
- Topic [[paypal-vault]]

## Raw Sources

- [[raw/paypal-new/api/save-with-purchase/save-payment-methods-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/api/save-with-purchase/save-payment-methods-2026-07-15|July 15, 2026 comparison snapshot]]
