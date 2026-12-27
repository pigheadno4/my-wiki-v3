---
title: "Braintree PayPal Order client integration (iOS v7)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/reference/general/paypal-advanced-options/paypal-order/client-side/ios/v7"
raw_files:
  - "braintree/docs/reference/general/paypal-advanced-options/paypal-order/client-side/ios/v7-2026-12-26.md"
tags: [braintree, paypal-braintree-integration, ios]
---

## Overview

The December 26, 2026 Braintree guide covers starting PayPal Order from a custom iOS button. Merchants must create, verify and link their PayPal account in the Braintree Control Panel, integrate the iOS SDK and obtain a client token (lines 17–19). The iOS v7 page links to v6 setup and does not establish v7 compatibility of the Swift example.

The example sets `BTPayPalCheckoutRequest.intent` to `.order` and calls `tokenizePayPalAccount` (lines 37–44). After customer consent and pop-up closure, successful tokenization returns a nonce. Send it to your server and use a Braintree server SDK call to associate it with the customer's payment method (lines 49–51). Lines 52–58 cover country support and checkout currency presentment.

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/docs/reference/general/paypal-advanced-options/paypal-order/client-side/ios/v7-2026-12-26|December 26, 2026 website snapshot]]
