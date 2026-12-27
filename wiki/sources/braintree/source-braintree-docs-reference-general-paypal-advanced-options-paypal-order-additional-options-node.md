---
title: "Braintree PayPal Order additional options (Node.js)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/reference/general/paypal-advanced-options/paypal-order/additional-options/node"
raw_files:
  - "braintree/docs/reference/general/paypal-advanced-options/paypal-order/additional-options/node-2026-12-26.md"
tags: [braintree, paypal-braintree-integration, node]
---

## Overview

The December 26, 2026 Braintree Node.js reference describes server-side options merchants can pass when creating a payment method for a PayPal Order. Merchants can update the buyer-approved cart amount but must keep the currency used at tokenization (lines 17–19).

The Order ID stays on Braintree for the order itself. PayPal records capture Order IDs as invoice numbers for lookup in the PayPal Console. Invoice numbers must be unique within the merchant’s PayPal business account (line 20).

Callback and Promise examples show `paymentMethodNonce` and `options.paypal` when creating a Vault customer with a payment method (lines 29–95) or adding a payment method to an existing customer (lines 97–151).

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/docs/reference/general/paypal-advanced-options/paypal-order/additional-options/node-2026-12-26|December 26, 2026 website snapshot]]
