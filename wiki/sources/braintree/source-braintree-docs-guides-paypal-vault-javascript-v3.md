---
title: "Braintree PayPal vaulted payments (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/paypal/vault/javascript/v3"
raw_files:
  - "braintree/docs/guides/paypal/vault/javascript/v3-2026-12-26.md"
tags: [braintree, paypal-braintree-integration, javascript]
---

## Overview

The December 26, 2026 guide covers future PayPal charges without the customer present. Examples require Braintree JavaScript SDK 3.90.0+. PayPal `checkout.js` is deprecated. Vault excludes Pay Later offers. Merchants must display amount and currency elsewhere in checkout (lines 7–11, 31–41, 396).

After consent, `onApprove` calls `tokenizePayment`. Send the resulting nonce to the server for `PaymentMethod.create` to vault the account or `Transaction.sale` to create a transaction (lines 172–197). Line 318 names `onPayPalSuccess` and `PayPalAccountNonce`, unlike the JavaScript examples.

- Changing payment methods uses One-time Payments, a client token for a customer ID with a vaulted PayPal Billing Agreement and `autoSetDataUserIdToken: true` (lines 203–210).
- Merchants must collect customer device data when initiating non-recurring transactions from Vault records (lines 322–349).

> [!warning] Pay Later guidance conflicts
> This guide excludes Pay Later from Vault and directs merchants to Checkout with Vault (line 37). The December 26 [[source-braintree-docs-guides-paypal-client-side-javascript-v3]] points to Vaulted Payments for a combination of features and Pay Later (line 858). The two guides disagree.

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/docs/guides/paypal/vault/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
