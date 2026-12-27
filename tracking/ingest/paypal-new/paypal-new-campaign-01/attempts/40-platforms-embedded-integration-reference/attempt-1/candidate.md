---
title: "PayPal developer portal · Soft descriptors and Partner SDK styles"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/embedded-integration/reference"
raw_files:
  - "paypal-new/platforms/embedded-integration/reference-2026-12-26.md"
  - "paypal-new/platforms/embedded-integration/reference-2026-07-15.md"
tags: [paypal, embedded-integration]
---

## Overview

Platforms can set soft descriptors for merchants’ transactions and customize the Partner SDK. PayPal limits descriptors to 22 characters and trims merchant names as needed. It uses the descriptor in the Orders v2 Create Order request, adding any required prefix. If omitted, PayPal uses the descriptor assigned when the partner delegated merchant account was created. If neither provides one, PayPal uses its internal logic (lines 19–29).

Lines 31–46 show `PAYPAL*` for PayPal wallet transactions, `PP*` for unbranded American Express transactions and no prefix for unbranded Visa, Mastercard or Discover transactions. Lines 48–69 illustrate theme token overrides during SDK initialization. Lines 71–1022 list the default PayPal theme tokens.

## Changes since July 15, 2026

December explicitly names the Orders v2 API (lines 27, 33 and 41) where July named the Orders API (lines 19, 25 and 33). The descriptor precedence, payment-type formats and SDK styling example remain the same in July lines 17–61 and December lines 25–69.

## Related

- Company [[paypal]]
- Topic [[paypal-embedded-integration]]

## Raw Sources

- [[raw/paypal-new/platforms/embedded-integration/reference-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/embedded-integration/reference-2026-07-15|July 15, 2026 comparison snapshot]]
