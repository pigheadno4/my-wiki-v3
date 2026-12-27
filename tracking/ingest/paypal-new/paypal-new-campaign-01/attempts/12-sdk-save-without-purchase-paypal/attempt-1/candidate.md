---
title: "PayPal developer portal · Save PayPal without a purchase using the SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/save-without-purchase/paypal"
raw_files:
  - "paypal-new/sdk/save-without-purchase/paypal-2026-12-26.md"
  - "paypal-new/sdk/save-without-purchase/paypal-2026-07-15.md"
tags: [paypal, vault]
---

## Overview

The JavaScript SDK v6 guide shows merchants how customers can save PayPal for future payments without a purchase. Enable vaulting for both sandbox and production apps before integrating (lines 26–52).

The browser initializes the SDK with a server-issued browser-safe client token and shows the button only if PayPal is eligible for `VAULT_WITHOUT_PAYMENT` (lines 137–180, 328–330). After customer approval, `onApprove` sends `data.vaultSetupToken` to the server for conversion into a long-lived payment token. PayPal recommends database storage and prohibits passing payment tokens to the browser (lines 183–231, 473–526).

PayPal requires Risk Data Acquisition for all customer-initiated transactions using PayPal or Venmo payment tokens. Missing risk data makes declines likely (line 63).

## Changes since July 15, 2026

July lines 19–32 describe live app setup. December lines 26–52 explicitly require vaulting for both apps before integration and add sandbox instructions to check **Accept payments** and confirm **Vault** under **Advanced options**.

## Related

- Company [[paypal]]
- Topic [[paypal-vault]]

## Raw Sources

- [[raw/paypal-new/sdk/save-without-purchase/paypal-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/sdk/save-without-purchase/paypal-2026-07-15|July 15, 2026 comparison snapshot]]
