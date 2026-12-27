---
title: "PayPal developer portal · Save Venmo for purchase later with JavaScript SDK v5"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/checkout/save-payment-methods/purchase-later/js-sdk/venmo"
raw_files:
  - "paypal-new/platforms/checkout/save-payment-methods/purchase-later/js-sdk/venmo-2026-12-26.md"
tags: [paypal, vault]
---

## Overview

The December 26, 2026 guide covers saving Venmo without a purchase using JavaScript SDK v5 in the US. Merchants and platforms must identify payers uniquely, have a PayPal Developer account and sandbox credentials and confirm business account approval. Platforms must onboard sellers. Enabling Vault in sandbox leaves live vetting outstanding (lines 25–43, 60–79).

The server generates a fresh payer ID token each time payment fields render. `createVaultSetupToken` returns the server-created setup token ID to the SDK. At `PAYER_ACTION_REQUIRED`, the payer authorizes only the vault connection through mobile App Switch, desktop QR code or fallback web login. In `onApprove`, send `vaultSetupToken` to the server for exchange through Payment Method Tokens v3. Store the resulting payment token and PayPal customer ID. Subsequent or recurring Orders v2 transactions reference the payment token (lines 83–89, 148, 182–186, 268–319, 355–390, 607).

**Risk warning.** PayPal requires Risk Data Acquisition using FraudNet and Magnes. Send FraudNet’s matching CMID in `PayPal-Client-Metadata-Id` on every customer-initiated saved-token charge. When the payer is absent, retain and send the device-data session’s CMID. Missing risk data makes declines likely (line 45).

Desktop App Switch, iframe rendering and teen accounts are unsupported. SDK v6 uses different client integration and callback payloads (lines 590–600).

## Integration detail

The separate Venmo setup examples use `usage_type` values `PLATFORM` and `MERCHANT` respectively (lines 220–265). The combined back-end sample pairs `MERCHANT` with platform-only attribution and auth assertion headers, which the guide explicitly tells merchants to omit (lines 461, 480–493).

## Related

- Company [[paypal]]
- Topic [[paypal-vault]]

## Raw Sources

- [[raw/paypal-new/platforms/checkout/save-payment-methods/purchase-later/js-sdk/venmo-2026-12-26|December 26, 2026 website snapshot]]
