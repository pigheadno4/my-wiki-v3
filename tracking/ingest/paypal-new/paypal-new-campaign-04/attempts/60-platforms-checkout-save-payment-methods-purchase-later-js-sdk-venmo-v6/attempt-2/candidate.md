---
title: "PayPal developer portal · Save Venmo for purchase later with JavaScript SDK v6"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/checkout/save-payment-methods/purchase-later/js-sdk/venmo-v6"
raw_files:
  - "paypal-new/platforms/checkout/save-payment-methods/purchase-later/js-sdk/venmo-v6-2026-12-26.md"
tags: [paypal, vault]
---

## Overview

The December 26, 2026 guide covers US-only Venmo saving without a purchase through JavaScript SDK v6. Platforms and marketplaces save a payer’s account in the seller’s vault. Sandbox setup requires a Vault-enabled app, an onboarded seller and a Venmo sandbox payer account obtained outside self-service. Going live requires seller onboarding and PayPal vetting (lines 15–37).

- Send the seller’s assertion and platform BN code on every PayPal call. Vault objects resolve only under the assertion that created them. A lookup under another assertion returns `404`. The recommended seller-scoped client token enables the optional, informational eligibility check. Client ID plus seller `merchantId` works for saving but `findEligibleMethods` fails (lines 47–54, 184).
- Call `start()` synchronously on click with the unawaited setup-token Promise. Resolution indicates token creation. Payer approval arrives in `onApprove`, where `orderId` equals `session.vaultSetupToken`. The server exchanges it through Payment Method Tokens v3 and stores the payment token’s vault ID and customer ID (lines 58–81, 316–325).
- Sandbox requires `sandboxSupport` and cannot test subsequent purchases. Remove it for live use (lines 70, 112, 331).
- PayPal requires Risk Data Acquisition. Send the matching FraudNet CMID even for absent payers or risk declines. In production, authenticate the payer and retrieve the vault ID and CMID from your own server records, never from the browser. Create an Orders v2 order with the same seller assertion and vault ID. Capture `APPROVED` orders. Verify capture status `COMPLETED` before fulfillment because completed orders can include declined payments (lines 39, 331–355).

## Integration detail

The Venmo setup-token request accepts `return_url` and `cancel_url` only with `app_switch_context`. For an in-app flow, set `source` to `NATIVE_APP` and omit `buyer_user_agent` (December line 282).

## Related

- Company [[paypal]]
- Topic [[paypal-vault]]

## Raw Sources

- [[raw/paypal-new/platforms/checkout/save-payment-methods/purchase-later/js-sdk/venmo-v6-2026-12-26|December 26, 2026 website snapshot]]
