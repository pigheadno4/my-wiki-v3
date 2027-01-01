---
title: "Braintree PayPal Order client integration (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/reference/general/paypal-advanced-options/paypal-order/client-side/javascript/v3"
raw_files:
  - "braintree/docs/reference/general/paypal-advanced-options/paypal-order/client-side/javascript/v3-2026-12-26.md"
tags: [braintree, paypal-braintree-integration, javascript]
---

## Overview

The December 26, 2026 guide covers PayPal Order in Braintree JavaScript v3. Access was limited to select merchants. Merchants must create, verify and link their PayPal account in the Braintree Control Panel and generate a client token on their server for initialization (lines 18–25). The examples require SDK 3.90.0 or higher. PayPal `checkout.js` is deprecated (line 46).

In `createPayment`, set `flow` to `checkout` and `intent` to `order`, and supply `amount` and `currency`. Intent and currency must match `loadPayPalSDK` (lines 225–237). After customer consent and pop-up closure, successful tokenization returns a nonce. Send it to the server for association with the customer's payment method through a Braintree server SDK call (line 270).

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/docs/reference/general/paypal-advanced-options/paypal-order/client-side/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
