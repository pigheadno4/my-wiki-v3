---
title: "PayPal developer portal · Save Venmo for purchase later with the Payment Method Tokens API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/checkout/save-payment-methods/purchase-later/payment-tokens-api/venmo"
raw_files:
  - "paypal-new/platforms/checkout/save-payment-methods/purchase-later/payment-tokens-api/venmo-2026-12-26.md"
tags: [paypal, vault]
---

## Overview

The December 26, 2026 guide covers US-only Venmo vaulting without a purchase through the server-side Payment Method Tokens v3 API. JavaScript SDK v5 is a separate option. Saving creates no order or capture (lines 24–39, 56–62).

Identify each payer uniquely, have a Venmo-enabled PayPal Business account and REST credentials, enable saving PayPal and Venmo payment methods, and handle redirects. Confirm live vault approval before launch (lines 43–50, 390–396). Platforms saving for sellers and direct merchants should follow their respective integration tabs throughout. Platforms reuse the original attribution and authorization assertion headers for status checks and token exchange (lines 87–91, 211, 235).

The server creates a setup token. The application redirects the payer to Venmo for consent. After return, retrieve the setup token and verify approval before exchanging it for a permanent payment token. Store its `id` and `customer.id`. For later charges without the payer present, pass the token as `payment_source.venmo.vault_id` to Orders v2 Create Order (lines 157, 185, 211–235, 275, 339).

PayPal requires Risk Data Acquisition using FraudNet and Magnes. For each customer-initiated saved-token charge, send the stored matching FraudNet session CMID in `PayPal-Client-Metadata-Id`. Missing risk data makes declines likely (line 52). When charging without the payer present, send the CMID retained from the FraudNet device-data session in the `PayPal-Client-Metadata-Id` header of the Create Order request (lines 52 and 339).

Desktop uses web redirects only. Iframes and teen accounts are unsupported. Sandbox cannot test subsequent saved-token purchases. Test those charges live (lines 376–388).

## Integration detail

For Venmo setup tokens, `user_action` replaces the deprecated `vault_instruction` field. The guide says integrations still sending `vault_instruction` continue to work (December line 75).

## Related

- Company [[paypal]]
- Topic [[paypal-vault]]

## Raw Sources

- [[raw/paypal-new/platforms/checkout/save-payment-methods/purchase-later/payment-tokens-api/venmo-2026-12-26|December 26, 2026 website snapshot]]
